# AP5c O4: neutraler Quellenstatus, keine fachliche Zertifizierung.
import importlib.util
import json
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('ap5c_core', Path(__file__).resolve().parents[2] / 'tools/local_dev/sourceguard_v2_core.py')
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)


def response(text=None, calls=None, reason='stop'):
    return {'choices': [{'message': {'content': text, 'tool_calls': calls}, 'finish_reason': reason}]}


def tool(name, key, result):
    return {name: {'spec': {'name': name, 'parameters': {'type': 'object', 'properties': {key: {'type': 'string'}}, 'required': [key]}}, 'callable': lambda **kw: result}}


def call(name, args):
    return {'id': 'c1', 'type': 'function', 'function': {'name': name, 'arguments': json.dumps(args)}}


class SourceStatusTests(unittest.IsolatedAsyncioTestCase):
    async def run_tool(self, name, key, value, result, **limits):
        async def complete(dialog, schemas, allow):
            if not dialog and allow:
                return response(calls=[call(name, {key: value})], reason='tool_calls')
            return response('Fachtext')
        answer, trace = await core.run_core([], tool(name, key, result), complete,
                                           allow_tools=True, allow_web=True, **limits)
        self.assertIn('Fachtext', answer)
        return trace, core.source_status(trace)

    async def test_no_retrieval(self):
        async def complete(*args):
            return response('Fürbitte')
        answer, trace = await core.run_core([], {}, complete)
        self.assertEqual(answer, 'Fürbitte')
        self.assertEqual(trace['model_calls'], 1)
        self.assertIn('Kein Quelltextabruf nachgewiesen', core.source_status(trace))
        self.assertIn('Bereits vorliegende Texte', core.source_status(trace))
        self.assertEqual(core.provenance_summary(trace), '')

    async def test_skill_is_not_source(self):
        _, status = await self.run_tool('view_skill', 'id', 'test', {'content': 'Anleitung'})
        self.assertIn('Kein Quelltextabruf nachgewiesen', status)

    async def test_search_only(self):
        for name in ('query_knowledge_files', 'search_web'):
            with self.subTest(name=name):
                _, status = await self.run_tool(name, 'query', 'Norm', 'Treffer')
                self.assertIn('Such-/Bestandsergebnisse übermittelt', status)
                self.assertIn('kein separater Quelltextabruf', status)

    async def test_delivered_document_and_web(self):
        for name, key, value, result in (
                ('view_knowledge_file', 'file_id', 'x', {'content': 'Quelltext'}),
                ('fetch_url', 'url', 'https://example.org', 'Quelltext aus Webabruf')):
            with self.subTest(name=name):
                _, status = await self.run_tool(name, key, value, result)
                self.assertIn('Text aus Dokument-/Webabruf an das Modell übermittelt', status)
                self.assertIn('Keine fachliche Belegprüfung', status)
                self.assertNotIn('Quelltext aus Webabruf', status)

    async def test_oversize_and_context_budget(self):
        for limits in ({'max_result_chars': 10}, {'input_bytes': 4096, 'max_result_chars': 100000}):
            with self.subTest(limits=limits):
                trace, status = await self.run_tool('fetch_url', 'url', 'https://example.org', 'x'*10000, **limits)
                self.assertIn('kein Quelltextabruf mit übermitteltem Text nachgewiesen', status)
                self.assertNotIn('Text aus Dokument-/Webabruf an das Modell übermittelt', status)
                event = next(e for e in trace['events'] if e['event'] == 'tool_result')
                self.assertTrue(event['status'] == 'oversize' or not event['submitted'])

    async def test_error_and_unverified_format(self):
        for result in ({'error': 'Fehler', 'content': 'Text'}, {'unknown': 'Text'}):
            with self.subTest(result=result):
                _, status = await self.run_tool('fetch_url', 'url', 'https://example.org', result)
                self.assertIn('Recherche/Abruf versucht', status)

    def test_unconfirmed_event(self):
        event = {'event': 'tool_result', 'name': 'fetch_url', 'executed': True, 'submitted': True,
                 'response_received': False, 'status': 'returned', 'read': {'kind': 'web_read', 'text_chars': 99}}
        self.assertIn('kein Quelltextabruf mit übermitteltem Text nachgewiesen', core.source_status({'model_calls': 2, 'events': [event]}))

    def test_no_model_call(self):
        self.assertEqual(core.source_status({'model_calls': 0, 'events': []}), '')

    def test_workspace_adoption_excludes_footer(self):
        text = '## Einleitung\n\nAnfang.\n\n## Schluss\n\nEnde.\n'
        footer = core.source_status({'model_calls': 1, 'events': []})
        state = {'text': '', 'approved': set(), 'frozen': set()}
        core.adopt_prior(state, ('freeze', 'einleitung', ''), text + footer)
        self.assertEqual(state['text'], text)
        self.assertEqual(core.work_text(core.work_output(text) + footer), text)

    async def test_pipe_footer_independent_of_diagnostics(self):
        async def complete(*args, **kwargs):
            return response('Fürbitte')
        users = types.ModuleType('open_webui.models.users')
        users.Users = types.SimpleNamespace(get_user_by_id=lambda uid: object())
        chat = types.ModuleType('open_webui.utils.chat')
        chat.generate_chat_completion = complete
        with patch.dict(sys.modules, {'open_webui.models.users': users, 'open_webui.utils.chat': chat}):
            for diagnostics in (False, True):
                pipe = core.Pipe()
                pipe.valves.SYNTHETIC_DEV_ENABLED = True
                pipe.valves.SHOW_DIAGNOSTICS = diagnostics
                answer = await pipe.pipe({'model': 'pipe', 'messages': [{'role': 'user', 'content': 'Fürbitte'}]}, __request__=object(), __user__={'id': 'u'})
                self.assertTrue(answer.startswith('Fürbitte'))
                self.assertEqual(answer.count(core.SOURCE_STATUS_MARKER), 1)
                self.assertEqual('Technische Diagnose' in answer, diagnostics)
                stripped = core.strip_historical_diagnostics([{'role': 'assistant', 'content': answer}])[0]['content']
                self.assertIn(core.SOURCE_STATUS_MARKER, stripped)
                self.assertNotIn('Technische Diagnose', stripped)
