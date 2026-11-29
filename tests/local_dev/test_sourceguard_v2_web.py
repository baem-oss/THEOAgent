# Name: test_sourceguard_v2_web.py
# Funktion: Regression des nativen Webdispatchers und der Abrufnachweise.
# Version: 0.4.4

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
        answer, trace = await core.run_core([], web(name, result), complete, allow_web=True, **options)
        # Außerhalb des Modellcallbacks prüfen: Der Core fängt Callback-Fehler ab.
        self.assertEqual(trace['tool_calls'], 1)
        events = [e for e in trace['events'] if e['event'] == 'tool_result']
        self.assertEqual(len(events), 1)
        self.assertTrue(events[0]['executed'])
        self.assertEqual(events[0]['name'], name)
        return answer, trace

    # Unabhängige Freigabe von Knowledge und Web in allen vier Kombinationen prüfen.
    async def test_separate_opt_in(self):
        all_tools = tools(lambda **kw: {}) | web('search_web', []) | web('fetch_url', {})
        for native, enabled, expected in [(False, False, []), (True, False, ['view_knowledge_file']),
                (False, True, ['search_web', 'fetch_url']), (True, True, ['view_knowledge_file', 'search_web', 'fetch_url'])]:
            offered = []
            async def complete(dialog, schemas, allow):
                offered.append(([s['function']['name'] for s in schemas], allow))
                return response('OK')
            answer, trace = await core.run_core([], all_tools, complete, allow_tools=native, allow_web=enabled)
            self.assertEqual(offered, [(expected, bool(expected))])
            self.assertEqual(trace['available_tools'], expected)
            self.assertEqual(trace['status'], 'COMPLETED')
            self.assertEqual(answer, 'OK')
        self.assertFalse(core.Pipe().valves.ENABLE_WEB_TOOLS)

    # Suchtreffer dürfen keinen Textabrufnachweis erzeugen.
    async def test_search_not_read(self):
        _, trace = await self.run_web('search_web', {'content': 'snippet', 'final_url': 'https://example.org/'})
        self.assertEqual(trace['tool_calls'], 1)
        summary = core.provenance_summary(trace)
        self.assertIn('Websuche: 1 Aufruf(e), davon 1 mit regulärer', summary)
        self.assertNotIn('Webtextabrufe dieser Antwort', summary)
        self.assertNotIn('snippet', summary)
        self.assertNotIn('example.org', summary)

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
        for result, status in (({'error': 'failed', 'content': 'text'}, 'tool_error'),
                               ({'content': ''}, 'returned')):
            _, trace = await self.run_web('fetch_url', result)
            event = next(e for e in trace['events'] if e['event'] == 'tool_result')
            self.assertEqual(event['status'], status)
            self.assertTrue(event['response_received'])
            self.assertEqual(core.provenance_summary(trace), '')

    async def test_oversize(self):
        _, trace = await self.run_web('fetch_url', {'content': 'x'*500}, max_result_chars=100)
        event = next(e for e in trace['events'] if e['event'] == 'tool_result')
        self.assertEqual(event['status'], 'oversize')
        self.assertTrue(event['response_received'])
        self.assertEqual(core.provenance_summary(trace), '')

    # Vertrauliche Query-Parameter nicht im Diagnoseregister ausgeben.
    async def test_query_not_in_trace(self):
        _, trace = await self.run_web('fetch_url', {'content': 'text', 'final_url': 'https://example.org/path?token=CANARY'})
        self.assertNotIn('CANARY', core.pack(trace))
        self.assertIn('Effektive URL nicht nachgewiesen', core.provenance_summary(trace))

    # Abgerufener, aber nicht weitergereichter Text zählt nicht als Nachweis.
    async def test_unsubmitted(self):
        _, trace = await self.run_web('fetch_url', {'content': 'x'*5000}, input_bytes=2000)
        event = next(e for e in trace['events'] if e['event'] == 'tool_result')
        self.assertEqual(event['status'], 'returned')
        self.assertFalse(event['submitted'])
        self.assertFalse(event['response_received'])
        self.assertEqual(trace['reason'], 'context_budget')
        self.assertEqual(core.provenance_summary(trace), '')

    # Zusammenhängenden Such- und Leseablauf mit zwei nativen Call-IDs prüfen.
    async def test_search_then_fetch(self):
        url = 'https://example.org/original'
        all_tools = web('search_web', [{'url': url, 'snippet': 'Suchtreffer'}]) | web(
            'fetch_url', {'content': 'Originaltext', 'final_url': url})
        requests = []

        async def complete(dialog, schemas, allow):
            requests.append(list(dialog))
            if len(requests) == 1:
                return response(calls=[call('search_web', {'query': 'Test'}, 's1')], reason='tool_calls')
            if len(requests) == 2:
                return response(calls=[call('fetch_url', {'url': url}, 'f1')], reason='tool_calls')
            return response('Fachantwort')

        answer, trace = await core.run_core([], all_tools, complete, allow_web=True)
        self.assertEqual(answer, 'Fachantwort')
        self.assertEqual(trace['status'], 'COMPLETED')
        self.assertEqual(trace['model_calls'], 3)
        self.assertEqual(trace['tool_calls'], 2)
        self.assertEqual(requests[1][-1]['tool_call_id'], 's1')
        self.assertIn('Suchtreffer', requests[1][-1]['content'])
        self.assertEqual(requests[2][-1]['tool_call_id'], 'f1')
        self.assertIn('Originaltext', requests[2][-1]['content'])
        events = [e for e in trace['events'] if e['event'] == 'tool_result']
        self.assertEqual([e['read']['kind'] for e in events], ['web_search', 'web_read'])
        self.assertTrue(all(e['executed'] and e['submitted'] and e['response_received'] for e in events))
        self.assertEqual(core.provenance_summary(trace).count(url), 1)
        self.assertNotIn('Suchtreffer', core.provenance_summary(trace))
