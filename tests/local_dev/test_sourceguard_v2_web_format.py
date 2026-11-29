# Name: test_sourceguard_v2_web_format.py
# Funktion: Rückgabeformat, unbestätigte Webabrufe und historische Diagnosebereinigung prüfen.
# Version: 0.4.3

import json
import unittest
from test_sourceguard_v2_core import core, response, call
from test_sourceguard_v2_web import web


class WebFormatTests(unittest.IsolatedAsyncioTestCase):
    async def fetch(self, result, url='https://example.org/requested', **options):
        async def complete(dialog, schemas, allow):
            if not dialog:
                return response(calls=[call('fetch_url', {'url': url})], reason='tool_calls')
            return response('Antwort')
        answer, trace = await core.run_core([], web('fetch_url', result), complete, allow_web=True, **options)
        self.assertEqual(trace['tool_calls'], 1)
        event = next(e for e in trace['events'] if e['event'] == 'tool_result')
        return event, core.provenance_summary(trace)

    # Native Textlieferung nach dem belegten OpenWebUI-Vertrag ausweisen.
    async def test_plain_text(self):
        event, summary = await self.fetch('CANARY_TEXT')
        self.assertEqual(event['read']['response_format'], 'plain_text')
        self.assertEqual(event['read']['text_chars'], len('CANARY_TEXT'))
        self.assertNotIn('effective_url', event['read']['returned'])
        self.assertTrue(event['response_received'])
        self.assertIn('Angefragte URL: https://example.org/requested', summary)
        self.assertIn('Effektive URL nicht nachgewiesen', summary)
        self.assertIn('**Webtextabrufe dieser Antwort**', summary)
        self.assertNotIn('CANARY', core.pack(event) + summary)

    async def test_native_error(self):
        event, summary = await self.fetch(json.dumps({'error': 'CANARY_FAILURE'}))
        self.assertEqual(event['status'], 'tool_error')
        self.assertEqual(summary, '')
        self.assertNotIn('CANARY', core.pack(event))

    async def test_truncated(self):
        event, summary = await self.fetch('Text\n\n[Content truncated...]')
        self.assertTrue(event['read']['truncated'])
        self.assertIn('(gekürzt)', summary)

    async def test_json_formats(self):
        for result, expected in ((json.dumps('CANARY_TEXT'), 'json_string'),
                                 ([{'data': 'CANARY_TEXT'}], 'json_array'),
                                 ({'markdown': 'CANARY_TEXT'}, 'json_object')):
            event, summary = await self.fetch(result)
            self.assertEqual(event['read']['response_format'], expected)
            self.assertTrue(event['read']['unverified_result'])
            self.assertIn('Nicht verifizierte Webwerkzeug-Rückgaben', summary)
            self.assertNotIn('CANARY', core.pack(event) + summary)
            if expected == 'json_object':
                self.assertEqual(event['read']['response_fields'], {'markdown': 'str'})

    async def test_structured_text_still_verified_as_return(self):
        event, summary = await self.fetch({'content': 'CANARY_TEXT', 'final_url': 'https://example.org/final'})
        self.assertEqual(event['read']['response_format'], 'json_object')
        self.assertEqual(event['read']['response_fields'], {'content': 'str', 'final_url': 'str'})
        self.assertEqual(event['read']['text_chars'], len('CANARY_TEXT'))
        self.assertIn('https://example.org/final', summary)
        self.assertNotIn('Nicht verifizierte', summary)
        self.assertNotIn('CANARY', core.pack(event) + summary)

    async def test_unknown_result_not_submitted_or_secret_url(self):
        event, summary = await self.fetch('x' * 5000, input_bytes=2000)
        self.assertFalse(event['submitted'])
        self.assertEqual(summary, '')
        event, summary = await self.fetch('Test', url='https://example.org/?token=CANARY')
        self.assertNotIn('CANARY', core.pack(event) + summary)
        self.assertNotIn('requested_url', event['read'])

    async def test_empty_plain_result(self):
        event, summary = await self.fetch('  ')
        self.assertEqual(event['read']['response_format'], 'plain_text')
        self.assertEqual(summary, '')

    # Nur eindeutig erkennbare Abschlussdiagnosen aus Assistententurns entfernen.
    async def test_history_cleanup_at_model_boundary(self):
        marker = '\n\n---\nTechnische Diagnose (kein fachliches Prüfsiegel)\n```json\n'
        trace = {'version': '0.4.1', 'events': [], 'available_tools': [], 'model_calls': 1,
                 'tool_calls': 0, 'status': 'COMPLETED', 'reason': 'stop'}
        tail = marker + json.dumps(trace) + '\n```'
        prefix = 'Fachtext\n\n---\n**Webtextabrufe dieser Antwort**\nQuelle'
        history = [{'role': 'assistant', 'content': prefix + tail},
                   {'role': 'assistant', 'content': 'Beispiel' + marker + '{}\n```'},
                   {'role': 'user', 'content': 'Nutzerzitat' + tail}]
        sent = []

        async def complete(dialog, schemas, allow):
            sent.extend(dialog)
            return response('Antwort')

        answer, current = await core.run_core(history, web('fetch_url', {}), complete, allow_web=True)
        self.assertEqual(answer, 'Antwort')
        self.assertEqual(current['available_tools'], ['fetch_url'])
        self.assertEqual(sent[0]['content'], prefix)
        self.assertEqual(sent[1:], history[1:])
        self.assertEqual(history[0]['content'], prefix + tail)

    def test_workspace_adoption_keeps_only_document(self):
        text = '## Einleitung\n\nText.\n'
        prior = text + '\n\n---\n**Nicht verifizierte Webwerkzeug-Rückgaben**\nHinweis'
        state = {'text': '', 'approved': set(), 'frozen': set()}
        core.adopt_prior(state, ('freeze', 'einleitung', ''), prior)
        self.assertEqual(state['text'], text)
