"""Offline stubs mirror v0.11.4 response formats, not a platform integration test."""
import asyncio
import importlib.util
import json
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location('probe', Path(__file__).resolve().parents[2] /
                                             'tools/local_dev/theoagent_retrieval_probe.py')
probe = importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe)

KB = 'kb-test'
FID = 'file-test'
NAME = 'CIC_B04_0860-0862_Taufe.md'
USER = {'id': 'test-user', 'role': 'user'}
LINES = ['# Synthetic', '### Can. 860', 'Synthetic 860', '### Can. 861',
         'Synthetic 861', '### Can. 862', 'Synthetic 862']


def make_tools(log, *, foreign=False, mismatch=False, truncated=False,
               bad_inventory=False, grep_error=False, wrong_user=False, folder=False, wrong_type=False):
    async def listing(**args):
        log.append(('list', args))
        return json.dumps({'knowledge_bases': [{'id': KB, 'file_count': 1,
            'files': [{'id': FID, 'filename': NAME}], 'has_more': bad_inventory}]})
    async def grep(**args):
        log.append(('grep', args))
        return '{"error": "Search exceeded 2s, narrow the pattern"}' if grep_error else (
            f'{FID}  {NAME}:4: ### Can. 861')
    async def view(**args):
        log.append(('view', args))
        return json.dumps({'id': 'different' if mismatch else FID, 'filename': NAME,
            'content': '\n'.join(f'{i}: {s}' for i, s in enumerate(LINES, 1)),
            'total_lines': len(LINES), 'showing_lines': f'1-{len(LINES)}',
            'truncated': truncated})
    result = {}
    for name, func, props in [
        ('list_knowledge', listing, {'knowledge_id':'string','skip':'integer','count':'integer'}),
        ('grep_knowledge_files', grep, {'pattern':'string','file_id':'string'}),
        ('view_knowledge_file', view, {'file_id':'string','start_line':'integer','end_line':'integer'})]:
        func.__extra_params__ = {'__user__': {'id':'other','role':'user'} if wrong_user else USER,
            '__model_knowledge__': [{'id':KB,'type':'collection','source':'folder' if folder else 'model'}]}
        result[name] = {'type':'custom' if wrong_type else 'builtin', 'tool_id':f'builtin:{name}',
            'callable':func, 'spec':{'name':name,'parameters':{
            'type':'object','properties':{k:{'type':v} for k,v in props.items()}}}}
    return result


class ProbeTests(unittest.TestCase):
    def run_probe(self, prompt='Can. 861', *, enabled=True, user=USER, metadata=None,
                  foreign='foreign-test', task=None, **options):
        pipe = probe.Pipe()
        pipe.valves.KNOWLEDGE_ID = KB
        pipe.valves.FOREIGN_TEST_FILE_ID = foreign
        pipe.valves.OPERATOR_APPROVED = enabled
        log = []
        raw = asyncio.run(pipe.pipe({'messages':[{'role':'user','content':prompt}]},
            make_tools(log, **options), metadata or {}, user, task))
        self.assertNotIn('Synthetic 861', raw)
        self.assertNotIn(FID, raw)
        return json.loads(raw), log

    def test_canon(self):
        r, log = self.run_probe()
        self.assertEqual(r['status'], 'pass')
        self.assertEqual((r['start_line'],r['end_line']), (4,5))
        self.assertEqual([x[0] for x in log], ['list','grep','view'])
        self.assertEqual(r['model_calls_by_probe'], 0)
        self.assertEqual(r['sha256'], self.run_probe()[0]['sha256'])

    def test_missing(self):
        r, log = self.run_probe('Can. 1753')
        self.assertEqual(r['status'], 'not_found')
        self.assertEqual(len(log), 1)

    def test_scope(self):
        r, log = self.run_probe('scope-test')
        self.assertEqual((r['status'], r['reason'], r['scope_blocks']), ('pass','blocked_scope',1))
        self.assertEqual(len(log), 1)

    def test_scope_fixture_inside(self):
        r, log = self.run_probe('scope-test', foreign=FID)
        self.assertEqual(r['reason'], 'invalid_foreign_fixture')
        self.assertEqual(len(log), 1)

    def test_no_operator_approval(self):
        r, log = self.run_probe(enabled=False)
        self.assertEqual(r['reason'], 'operator_approval_required')
        self.assertEqual(log, [])

    def test_admin(self):
        r, log = self.run_probe(user={'id':'admin','role':'admin'})
        self.assertEqual(r['reason'], 'non_admin_required')
        self.assertEqual(log, [])

    def test_approval_ask(self):
        r, log = self.run_probe(metadata={'params':{'tool_approval_mode':'ask'}})
        self.assertEqual(r['reason'], 'tool_approval_not_full')
        self.assertEqual(log, [])

    def test_unrelated_folder(self):
        r, log = self.run_probe(folder=True)
        self.assertEqual(r['reason'], 'collection_not_model_assigned')
        self.assertEqual(log, [])

    def test_non_builtin(self):
        r, log = self.run_probe(wrong_type=True)
        self.assertEqual(r['reason'], 'non_builtin_tool')
        self.assertEqual(log, [])

    def test_wrong_bound_user(self):
        r, log = self.run_probe(wrong_user=True)
        self.assertEqual(r['reason'], 'user_binding_mismatch')
        self.assertEqual(log, [])

    def test_task(self):
        r, log = self.run_probe(task='title_generation')
        self.assertEqual(r['reason'], 'task_not_allowed')
        self.assertEqual(log, [])

    def test_attachments(self):
        r, log = self.run_probe(metadata={'files':[{'id':'attachment'}]})
        self.assertEqual(r['reason'], 'attached_context_not_allowed')
        self.assertEqual(log, [])

    def test_invalid_prompt(self):
        r, log = self.run_probe('Read private file')
        self.assertEqual(r['status'], 'blocked')
        self.assertEqual(log, [])

    def test_partial_inventory(self):
        r, log = self.run_probe(bad_inventory=True)
        self.assertEqual(r['reason'], 'incomplete_inventory')
        self.assertEqual(len(log), 1)

    def test_grep_error(self):
        r, log = self.run_probe(grep_error=True)
        self.assertEqual(r['reason'], 'grep_failed')
        self.assertEqual(len(log), 2)

    def test_identity(self):
        r, log = self.run_probe(mismatch=True)
        self.assertEqual(r['reason'], 'returned_identity_mismatch')
        self.assertNotIn('sha256', r)

    def test_truncation(self):
        r, log = self.run_probe(truncated=True)
        self.assertEqual(r['reason'], 'incomplete_view')
        self.assertNotIn('sha256', r)

    def test_extra_params(self):
        schemas = probe.prepare_tools(make_tools([]))
        self.assertFalse(probe.validate_args({'file_id':FID,'__user__':{}},
                                            schemas['view_knowledge_file']))


if __name__ == '__main__':
    unittest.main()
