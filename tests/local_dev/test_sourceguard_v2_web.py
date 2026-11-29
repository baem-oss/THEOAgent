# Name: test_sourceguard_v2_web.py
# Funktion: Regression des nativen Webdispatchers und der Abrufnachweise.
# Version: 0.4.0

import unittest
from test_sourceguard_v2_core import core, response, call, tools


# Synthetische Werkzeugantworten mit dem minimalen nativen Parameterschema.
def web(name, result):
    key = 'query' if name == 'search_web' else 'url'
    return {name: {'spec': {'name': name, 'parameters': {'type': 'object',
            'properties': {key: {'type': 'string'}}, 'required': [key]}},
            'callable': lambda **kw: result}}


class WebTests(unittest.IsolatedAsyncioTestCase):
    async def run_web(self, name, result, **options):
        key = 'query' if name == 'search_web' else 'url'
        async def complete(dialog, schemas, allow):
            if not dialog:
                return response(calls=[call(name, {key: 'https://example.org/requested'})], reason='tool_calls')
            return response('Antwort')
        return await core.run_core([], web(name, result), complete, allow_web=True, **options)

    # Unabhängige Freigabe von Knowledge und Web in allen vier Kombinationen prüfen.
    async def test_separate_opt_in(self):
        all_tools = tools(lambda **kw: {}) | web('search_web', []) | web('fetch_url', {})
        for native, enabled, expected in [(False, False, []), (True, False, ['view_knowledge_file']),
                (False, True, ['search_web', 'fetch_url']), (True, True, ['view_knowledge_file', 'search_web', 'fetch_url'])]:
            async def complete(dialog, schemas, allow):
                self.assertEqual([s['function']['name'] for s in schemas], expected)
                return response('OK')
            await core.run_core([], all_tools, complete, allow_tools=native, allow_web=enabled)
        self.assertFalse(core.Pipe().valves.ENABLE_WEB_TOOLS)

    # Suchtreffer dürfen keinen Textabrufnachweis erzeugen.
    async def test_search_not_read(self):
        _, trace = await self.run_web('search_web', {'content': 'snippet', 'final_url': 'https://example.org/'})
        self.assertEqual(trace['tool_calls'], 1)
        self.assertEqual(core.provenance_summary(trace), '')

    # Angefragte URL und tatsächlich zurückgegebene URL unterscheiden.
    async def test_effective_url(self):
        _, trace = await self.run_web('fetch_url', {'content': 'original text', 'final_url': 'https://example.org/final'})
        summary = core.provenance_summary(trace)
        self.assertIn('https://example.org/final', summary)
        self.assertNotIn('requested', summary)
        self.assertNotIn('original text', core.pack(trace))

    async def test_unknown_url(self):
        _, trace = await self.run_web('fetch_url', {'content': 'text', 'url': 'https://example.org/requested'})
        self.assertIn('Effektive URL nicht nachgewiesen', core.provenance_summary(trace))

    async def test_failed_or_empty(self):
        for result in ({'error': 'failed', 'content': 'text'}, {'content': ''}, 'plain unstructured text'):
            _, trace = await self.run_web('fetch_url', result)
            self.assertEqual(core.provenance_summary(trace), '')

    async def test_oversize(self):
        _, trace = await self.run_web('fetch_url', {'content': 'x'*500}, max_result_chars=100)
        self.assertEqual(core.provenance_summary(trace), '')

    # Vertrauliche Query-Parameter nicht im Diagnoseregister ausgeben.
    async def test_query_not_in_trace(self):
        _, trace = await self.run_web('fetch_url', {'content': 'text', 'final_url': 'https://example.org/path?token=CANARY'})
        self.assertNotIn('CANARY', core.pack(trace))
        self.assertIn('Effektive URL nicht nachgewiesen', core.provenance_summary(trace))

    # Abgerufener, aber nicht weitergereichter Text zählt nicht als Nachweis.
    async def test_unsubmitted(self):
        _, trace = await self.run_web('fetch_url', {'content': 'x'*5000}, input_bytes=2000)
        self.assertEqual(core.provenance_summary(trace), '')
