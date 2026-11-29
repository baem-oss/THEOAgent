# Name: test_sourceguard_v2_ap4.py
# Funktion: Regression der AP4-Findings zur Ausgabe und historischen Suchprovenienz.
# Version: 0.4.4

import json
import unittest
from test_sourceguard_v2_core import core, response, call
from test_sourceguard_v2_web import web


class AP4Tests(unittest.IsolatedAsyncioTestCase):
    async def test_serialized_only(self):
        async def complete(*args):
            return response('<|tool_call>call:grep_knowledge_files{pattern:xyz}<tool_call|>')
        answer, trace = await core.run_core([], {}, complete)
        self.assertEqual(trace['status'], 'INCOMPLETE')
        self.assertEqual(trace['reason'], 'serialized_tool_call')
        self.assertNotIn('grep_knowledge_files', answer)

    async def test_serialized_after_useful_text(self):
        async def complete(*args):
            return response('Fachlicher Teil.\n<|tool_call|>call:search_web{}')
        answer, trace = await core.run_core([], {}, complete)
        self.assertTrue(answer.startswith('Fachlicher Teil.'))
        self.assertNotIn('search_web', answer)
        self.assertEqual(trace['status'], 'INCOMPLETE')

    async def test_normal_text_unchanged(self):
        async def complete(*args):
            return response('Ein Werkzeugaufruf ist keine Quellenlektüre.')
        answer, trace = await core.run_core([], {}, complete)
        self.assertEqual(answer, 'Ein Werkzeugaufruf ist keine Quellenlektüre.')
        self.assertEqual(trace['status'], 'COMPLETED')

    def test_search_counts_and_history(self):
        event = {'event': 'tool_result', 'name': 'grep_knowledge_files', 'executed': True,
                 'submitted': True, 'response_received': True, 'status': 'returned'}
        trace = {'version': '0.4.3', 'events': [event, dict(event, status='tool_error'),
                 dict(event, submitted=False, response_received=False), dict(event, executed=False)],
                 'available_tools': [], 'model_calls': 4, 'tool_calls': 3,
                 'status': 'COMPLETED', 'reason': 'stop'}
        summary = core.search_provenance(trace)
        self.assertIn('Textsuche: 3 Aufruf(e), davon 1 mit regulärer', summary)
        marker = '\n\n---\nTechnische Diagnose (kein fachliches Prüfsiegel)\n'
        tail = marker + chr(96)*3 + 'json\n' + json.dumps(trace) + '\n' + chr(96)*3
        for prefix in ('Fachtext', 'Fachtext' + summary):
            original = [{'role': 'assistant', 'content': prefix + tail}]
            clean = core.strip_historical_diagnostics(original)
            self.assertEqual(clean[0]['content'], 'Fachtext' + summary)
            self.assertEqual(original[0]['content'], prefix + tail)

    async def test_search_without_diagnostics(self):
        async def complete(dialog, schemas, allow):
            if not dialog:
                return response(calls=[call('search_web', {'query': 'synthetic'})], reason='tool_calls')
            return response('Antwort')
        # Das native Suchschema aus dem bestehenden Web-Testhelfer übernehmen.
        offered = web('search_web', 'CANARY_TEXT')
        _, trace = await core.run_core([], offered, complete, allow_web=True)
        summary = core.provenance_summary(trace)
        self.assertIn('Websuche: 1 Aufruf(e), davon 1 mit regulärer', summary)
        self.assertNotIn('CANARY', summary)

    async def test_serialized_after_budget(self):
        async def complete(dialog, schemas, allow):
            if allow:
                return response(calls=[call('search_web', {'query': 'test'})], reason='tool_calls')
            return response('<|tool_call>call:search_web{}')
        answer, trace = await core.run_core([], web('search_web', 'text'), complete,
                                            allow_web=True, max_calls=1)
        self.assertEqual(trace['status'], 'INCOMPLETE')
        self.assertEqual(trace['reason'], 'serialized_tool_call')
        self.assertEqual(trace['tool_calls'], 1)
        self.assertEqual(trace['prior_reason'], 'budget')
        self.assertNotIn('search_web', answer)

    def test_workspace_adoption_excludes_search_summary(self):
        text = '## Einleitung\n\nText.\n'
        state = {'text': '', 'approved': set(), 'frozen': set()}
        core.adopt_prior(state, ('freeze', 'einleitung', ''),
                         text + core.SEARCH_SUMMARY_MARKER + '\nNachweis')
        self.assertEqual(state['text'], text)
