# Synthetische Kontrollflusstests, keine fachliche Modellprüfung.
import importlib.util
import json
import unittest
from pathlib import Path

p = Path(__file__).resolve().parents[2] / 'tools/local_dev/sourceguard_v2_core.py'
spec = importlib.util.spec_from_file_location('completion_review_core', p)
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)


def result(text=None, name=None, args=None, cid='c1'):
    calls = None if name is None else [
        {'id': cid, 'type': 'function', 'function': {
            'name': name, 'arguments': json.dumps(args or {})}}]
    return {'choices': [{'message': {'content': text, 'tool_calls': calls},
                         'finish_reason': 'tool_calls' if calls else 'stop'}]}


def entry(name, value, properties=None):
    return {'spec': {'name': name, 'parameters': {'type': 'object',
             'properties': properties or {}, 'additionalProperties': False}},
            'callable': lambda **kw: value}


def available():
    return {
        'query_knowledge_files': entry('query_knowledge_files', [{'text': 'synthetic hit'}]),
        'view_skill': entry('view_skill', {'name': 'synthetic', 'content': 'Skill text'},
                            {'id': {'type': 'string'}}),
        'view_knowledge_file': entry('view_knowledge_file',
                                    {'id': 'doc', 'content': 'synthetic original'},
                                    {'file_id': {'type': 'string'}}),
        'fetch_url': entry('fetch_url', {'content': 'synthetic web text'},
                           {'url': {'type': 'string'}}),
    }


class CompletionReviewTests(unittest.IsolatedAsyncioTestCase):
    async def sequence(self, replies, *, enabled=True, tools=None,
                       messages=None, **options):
        observed = []
        replies = iter(replies)

        async def complete(dialog, schemas, allow):
            observed.append((dialog, schemas, allow))
            item = next(replies)
            if isinstance(item, Exception):
                raise item
            return item

        opts = dict(allow_tools=True, allow_web=True, completion_review=enabled)
        opts.update(options)
        answer, trace = await core.run_core(
            messages if messages is not None else [
                {'role': 'system', 'content': 'Original instructions'},
                {'role': 'user', 'content': 'Original user request'}],
            available() if tools is None else tools, complete, **opts)
        return answer, trace, observed

    async def test_no_events_no_review(self):
        a, t, calls = await self.sequence([result('creative text')])
        self.assertEqual(a, 'creative text')
        self.assertEqual(t['model_calls'], 1)
        self.assertNotIn('completion_review', t)

    async def test_disabled_is_legacy(self):
        a, t, calls = await self.sequence([
            result(name='query_knowledge_files'), result('draft')], enabled=False)
        self.assertEqual(a, 'draft')
        self.assertEqual(t['model_calls'], 2)
        self.assertNotIn('completion_review', t)

    async def test_search_review_then_read(self):
        a, t, calls = await self.sequence([
            result(name='query_knowledge_files'), result('unique candidate secret'),
            result(name='view_knowledge_file', args={'file_id': 'doc'}, cid='c2'),
            result('corrected')], secrets=('secret',))
        self.assertEqual(a, 'corrected')
        self.assertEqual((t['model_calls'], t['tool_calls']), (4, 2))
        self.assertEqual(t['completion_review'], {
            'status': 'started', 'trigger': 'search_without_document_read',
            'source_text_delivered': True})
        dialog, schemas, allow = calls[2]
        self.assertTrue(allow)
        self.assertIn(core.COMPLETION_REVIEW_NOTE, dialog[0]['content'])
        self.assertNotIn('unique candidate', dialog[0]['content'])
        self.assertEqual(dialog[-2], {'role': 'assistant', 'content': 'unique candidate [REDACTED]'})
        self.assertEqual(dialog[-1]['content'], core.COMPLETION_REVIEW_CONTINUE)
        self.assertIn('synthetic hit', dialog[-3]['content'])
        self.assertNotIn('unique candidate', json.dumps(t))
        self.assertNotIn('synthetic original', json.dumps(t))
        self.assertIn('Text aus Dokument-/Webabruf', core.source_status(t))

    async def test_skill_only_creative_can_confirm(self):
        a, t, calls = await self.sequence([
            result(name='view_skill', args={'id': 'liturgische-texte'}),
            result('creative'), result('creative')])
        self.assertEqual(a, 'creative')
        self.assertEqual(t['completion_review']['trigger'], 'skill_without_document_read')
        self.assertFalse(t['completion_review']['source_text_delivered'])
        self.assertEqual((t['model_calls'], t['tool_calls']), (3, 1))

    async def test_no_read_after_review_no_loop(self):
        a, t, calls = await self.sequence([
            result(name='query_knowledge_files'), result('unsupported draft'),
            result('Required source unavailable; incomplete.')])
        self.assertEqual(a, 'Required source unavailable; incomplete.')
        self.assertEqual(t['model_calls'], 3)
        self.assertFalse(t['completion_review']['source_text_delivered'])
        self.assertIn('kein separater Quelltextabruf', core.source_status(t))

    async def test_delivered_document_no_review(self):
        a, t, calls = await self.sequence([
            result(name='query_knowledge_files'),
            result(name='view_knowledge_file', args={'file_id': 'doc'}, cid='c2'),
            result('answer')])
        self.assertEqual(a, 'answer')
        self.assertNotIn('completion_review', t)

    async def test_supplied_original_not_forced(self):
        messages = [{'role': 'user', 'content': 'Original source: synthetic text.'}]
        a, t, calls = await self.sequence([
            result(name='view_skill', args={'id': 'test'}), result('answer'),
            result('answer')], messages=messages)
        self.assertEqual(a, 'answer')
        self.assertEqual(t['tool_calls'], 1)
        self.assertEqual(calls[2][0][1], messages[0])

    async def test_no_read_tool_skips(self):
        tools = {'query_knowledge_files': available()['query_knowledge_files']}
        a, t, calls = await self.sequence([
            result(name='query_knowledge_files'), result('answer')], tools=tools)
        self.assertEqual(a, 'answer')
        self.assertEqual(t['completion_review']['reason'], 'no_read_tool')
        self.assertEqual(t['model_calls'], 2)

    async def test_round_budget_skips(self):
        a, t, calls = await self.sequence([
            result(name='query_knowledge_files'), result('answer')], max_rounds=2)
        self.assertIn(core.COMPLETION_REVIEW_LIMIT, a)
        self.assertEqual(t['completion_review']['reason'], 'budget')
        self.assertEqual(t['model_calls'], 2)

    async def test_context_budget_skips(self):
        a, t, calls = await self.sequence([
            result(name='query_knowledge_files'), result('x' * 5000)], input_bytes=4096)
        self.assertEqual(t['completion_review']['reason'], 'context_budget')
        self.assertIn(core.COMPLETION_REVIEW_LIMIT, a)
        self.assertEqual(t['model_calls'], 2)

    async def test_review_error_no_unchecked_draft_release(self):
        a, t, calls = await self.sequence([
            result(name='query_knowledge_files'), result('unsupported draft'),
            ValueError('failure')])
        self.assertEqual(t['status'], 'INCOMPLETE')
        self.assertEqual(t['reason'], 'model_unavailable')
        self.assertNotIn('unsupported draft', a)
        self.assertFalse(t['completion_review']['source_text_delivered'])

    async def test_failed_search_triggers(self):
        tools = available()
        tools['query_knowledge_files'] = entry('query_knowledge_files', {'error': 'synthetic'})
        a, t, calls = await self.sequence([
            result(name='query_knowledge_files'), result('draft'), result('unverified')], tools=tools)
        self.assertEqual(t['completion_review']['trigger'], 'search_without_document_read')
        self.assertEqual(t['model_calls'], 3)

    async def test_no_tools_no_review(self):
        a, t, calls = await self.sequence([result('answer')],
                                          allow_tools=False, allow_web=False)
        self.assertEqual(a, 'answer')
        self.assertNotIn('completion_review', t)
        self.assertFalse(calls[0][2])

    def test_shared_evidence_predicate(self):
        event = {'event': 'tool_result', 'name': 'fetch_url', 'executed': True,
                 'submitted': True, 'response_received': True, 'status': 'returned',
                 'read': {'kind': 'web_read', 'text_chars': 10}}
        trace = {'model_calls': 2, 'events': [event]}
        self.assertTrue(core.source_text_delivered(trace))
        self.assertIn('Text aus Dokument-/Webabruf', core.source_status(trace))
        for key, value in [('executed', False), ('submitted', False),
                           ('response_received', False), ('status', 'oversize')]:
            e = dict(event, **{key: value})
            self.assertFalse(core.source_text_delivered({'events': [e]}))
        for chars in (0, -1, True):
            e = dict(event, read={'kind': 'web_read', 'text_chars': chars})
            self.assertFalse(core.source_text_delivered({'events': [e]}))

    def test_default_off(self):
        self.assertFalse(core.Pipe().valves.ENABLE_COMPLETION_REVIEW)


if __name__ == '__main__':
    unittest.main()
