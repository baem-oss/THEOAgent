# Name: test_sourceguard_v2_ap5b.py
# Funktion: Regression der Ressourcensteuerung, Abschlussrunde und Diagnostik in AP5b.
# Version: 0.4.5

import importlib.util
import json
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('ap5b_core', Path(__file__).resolve().parents[2] / 'tools/local_dev/sourceguard_v2_core.py')
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)


def response(text=None, calls=None, reason='stop', **fields):
    return dict(fields, choices=[{'message': {'content': text, 'tool_calls': calls}, 'finish_reason': reason}])


def call(name, args, cid='c1'):
    return {'id': cid, 'type': 'function', 'function': {'name': name, 'arguments': json.dumps(args)}}


def tool(name, key, fn):
    return {name: {'spec': {'name': name, 'parameters': {'type': 'object', 'properties': {key: {'type': 'string'}}, 'required': [key]}}, 'callable': fn}}


def events(trace):
    return [e for e in trace['events'] if e['event'] == 'tool_result']


class AP5bTests(unittest.IsolatedAsyncioTestCase):
    async def test_large_web_result_and_honest_error(self):
        result = 'Normtext ' * 18000
        for limit in (60000, 200000):
            async def complete(dialog, schemas, allow):
                if not dialog:
                    return response(calls=[call('fetch_url', {'url': 'https://example.org/norm'})], reason='tool_calls')
                if limit == 200000:
                    self.assertEqual(dialog[-1]['content'], result)
                else:
                    self.assertIn('no range retrieval available', dialog[-1]['content'])
                    self.assertNotIn('Normtext', dialog[-1]['content'])
                return response('Antwort')
            _, trace = await core.run_core([], tool('fetch_url', 'url', lambda **kw: result), complete,
                                           allow_web=True, input_bytes=500000, max_result_chars=limit)
            e = events(trace)[0]
            self.assertEqual(e['status'], 'returned' if limit == 200000 else 'oversize')
            self.assertTrue(e['submitted'] and e['response_received'])
            self.assertNotIn('Normtext', core.pack(trace))
            self.assertEqual(bool(core.provenance_summary(trace)), limit == 200000)

    async def test_large_result_still_respects_byte_budget(self):
        async def complete(dialog, schemas, allow):
            return response(calls=[call('fetch_url', {'url': 'https://example.org'})], reason='tool_calls') if allow else response('Begrenzt')
        _, trace = await core.run_core([], tool('fetch_url', 'url', lambda **kw: 'ä'*100000), complete,
                                       allow_web=True, max_result_chars=200000, input_bytes=150000)
        self.assertEqual(trace['reason'], 'context_budget')
        self.assertFalse(events(trace)[0]['submitted'])
        self.assertEqual(core.provenance_summary(trace), '')

    async def test_final_schema_experiment_and_prior_reason(self):
        for variant in (False, True):
            async def complete(dialog, schemas, allow):
                if allow:
                    return response(calls=[call('search_web', {'query': 'Norm'})], reason='tool_calls')
                self.assertEqual(bool(schemas), variant)
                self.assertEqual(dialog[-1]['role'], 'tool')
                return response('')
            answer, trace = await core.run_core([], tool('search_web', 'query', lambda **kw: 'Treffer'), complete,
                                                allow_web=True, max_calls=1, final_with_schemas=variant)
            self.assertEqual((trace['status'], trace['reason'], trace['prior_reason']), ('INCOMPLETE', 'empty_response', 'budget'))
            self.assertIn('Modellantwort blieb leer', answer)
            self.assertEqual(trace['events'][-1]['schema_count'], int(variant))
            self.assertTrue(trace['events'][-1]['final_round'])

    async def test_final_never_executes_calls(self):
        async def complete(dialog, schemas, allow):
            return response(calls=[call('search_web', {'query': 'Norm'}, 'a' if allow else 'b')], reason='tool_calls')
        _, trace = await core.run_core([], tool('search_web', 'query', lambda **kw: 'Treffer'), complete,
                                       allow_web=True, max_calls=1, final_with_schemas=True)
        self.assertEqual(trace['tool_calls'], 1)
        self.assertEqual(trace['reason'], 'unexpected_calls')
        self.assertEqual(trace['prior_reason'], 'budget')

    async def test_identical_results_not_reexecuted(self):
        for result in ('Text', 'x'*500):
            count = []
            def fetch(**kw):
                count.append(1)
                return result
            async def complete(dialog, schemas, allow):
                if not dialog:
                    return response(calls=[call('fetch_url', {'url': 'https://example.org'}, 'a')], reason='tool_calls')
                if dialog[-1]['tool_call_id'] == 'a':
                    return response(calls=[call('fetch_url', {'url': 'https://example.org'}, 'b')], reason='tool_calls')
                self.assertIn('Identical request', dialog[-1]['content'])
                return response('Antwort')
            _, trace = await core.run_core([], tool('fetch_url', 'url', fetch), complete, allow_web=True, max_result_chars=100)
            self.assertEqual(len(count), 1)
            self.assertEqual(trace['tool_calls'], 1)
            self.assertEqual(trace['status'], 'COMPLETED')
            self.assertEqual(events(trace)[1]['rejection_reason'], 'duplicate')
            self.assertFalse(events(trace)[1]['executed'])

    async def test_error_can_be_retried(self):
        count = []
        def fetch(**kw):
            count.append(1)
            if len(count) == 1:
                raise TimeoutError()
            return 'Text'
        async def complete(dialog, schemas, allow):
            if not dialog or dialog[-1]['tool_call_id'] == 'a':
                return response(calls=[call('fetch_url', {'url': 'https://example.org'}, 'b' if dialog else 'a')], reason='tool_calls')
            self.assertEqual(dialog[-1]['content'], 'Text')
            return response('Antwort')
        _, trace = await core.run_core([], tool('fetch_url', 'url', fetch), complete, allow_web=True)
        self.assertEqual(trace['tool_calls'], 2)
        self.assertEqual(trace['status'], 'COMPLETED')
        self.assertEqual([e['status'] for e in events(trace)], ['tool_error', 'returned'])

    async def test_blank_ids_and_safe_rejected_names(self):
        async def complete(dialog, schemas, allow):
            if not dialog:
                return response(calls=[call('view_knowledge_file', {'file_id': '  '}, 'a'),
                                       call('browser.search', {}, 'b'), call('sk-or-v1-'+'X'*30, {}, 'c')], reason='tool_calls')
            return response('Begrenzt')
        _, trace = await core.run_core([], tool('view_knowledge_file', 'file_id', lambda **kw: self.fail('unzulässig')),
                                       complete, allow_tools=True)
        self.assertEqual(trace['tool_calls'], 0)
        self.assertEqual(events(trace)[1]['rejected_name'], 'browser.search')
        self.assertNotIn('rejected_name', events(trace)[2])
        self.assertNotIn('X'*30, core.pack(trace))

    async def test_usage_and_structured_text_length(self):
        async def complete(dialog, schemas, allow):
            if not dialog:
                return response(calls=[call('fetch_url', {'url': 'https://example.org'})], reason='tool_calls')
            return response('Antwort', model='google/gemma-4-31b-it', usage={'prompt_tokens': 600, 'completion_tokens': 30, 'completion_tokens_details': {'reasoning_tokens': 10}})
        _, trace = await core.run_core([], tool('fetch_url', 'url', lambda **kw: {'content': 'Text'}), complete, allow_web=True)
        self.assertIn('4 Zeichen Text geliefert', core.provenance_summary(trace))
        e = trace['events'][-1]
        self.assertEqual((e['reported_model'], e['completion_tokens'], e['reasoning_tokens']), ('google/gemma-4-31b-it', 30, 10))

    async def test_no_tool_for_creative_task_and_freeze(self):
        async def complete(dialog, schemas, allow):
            return response('Fürbitte')
        answer, trace = await core.run_core([], {}, complete, final_with_schemas=True)
        self.assertEqual((answer, trace['model_calls'], trace['tool_calls']), ('Fürbitte', 1, 0))
        text = '## Einleitung\n\nGott begleitet uns.\n\n## Hauptteil\n\nHoffnung.\n'
        adopted, _, _ = await core.workspace_turn([{'role': 'user', 'content': 'Verwende folgende Arbeitsfassung:\n'+text}], {}, complete)
        history = [{'role': 'user', 'content': 'Verwende folgende Arbeitsfassung:\n'+text}, {'role': 'assistant', 'content': adopted}, {'role': 'user', 'content': 'Friere die Einleitung ein.'}]
        frozen, _, _ = await core.workspace_turn(history, {}, complete)
        history += [{'role': 'assistant', 'content': frozen}, {'role': 'user', 'content': 'Überarbeite die Einleitung: kürzer.'}]
        _, state, trace = await core.workspace_turn(history, {}, complete)
        self.assertEqual(state['text'], text)
        self.assertEqual((trace['reason'], trace['model_calls']), ('workspace_blocked', 0))

    async def test_pipe_configuration_and_final_tool_choice(self):
        payloads = []
        async def generate(request, payload, user):
            payloads.append(payload)
            if len(payloads) <= 10:
                return response(calls=[call('search_web', {'query': str(len(payloads))}, str(len(payloads)))], reason='tool_calls')
            return response('Teil')
        modules = {name: types.ModuleType(name) for name in ('open_webui', 'open_webui.models', 'open_webui.models.users', 'open_webui.utils', 'open_webui.utils.chat')}
        modules['open_webui.models.users'].Users = types.SimpleNamespace(get_user_by_id=lambda uid: object())
        modules['open_webui.utils.chat'].generate_chat_completion = generate
        pipe = core.Pipe()
        pipe.valves.SYNTHETIC_DEV_ENABLED = True
        pipe.valves.ENABLE_WEB_TOOLS = True
        pipe.valves.INPUT_BYTES = 500000
        pipe.valves.MAX_RESULT_CHARS = 200000
        pipe.valves.FINAL_WITH_SCHEMAS = True
        pipe.valves.SHOW_DIAGNOSTICS = True
        with patch.dict(sys.modules, modules):
            answer = await pipe.pipe({'model': 'pipe', 'messages': [{'role': 'user', 'content': 'Test'}]}, tool('search_web', 'query', lambda **kw: 'Treffer'), __request__=object(), __user__={'id': 'synthetic'})
        self.assertEqual(len(payloads), 11)
        self.assertEqual(payloads[0]['tool_choice'], 'auto')
        self.assertEqual(payloads[-1]['tool_choice'], 'none')
        self.assertTrue(payloads[-1]['tools'])
        trace = json.loads(answer.split('```json\n')[-1].split('\n```')[0])
        self.assertEqual(trace['version'], '0.4.6')
        self.assertEqual(trace['configuration']['max_result_chars'], 200000)
        self.assertEqual(trace['configuration']['target_model'], 'google/gemma-4-31b-it')
        self.assertEqual(trace['tool_calls'], 10)


if __name__ == '__main__':
    unittest.main()
