# Name: test_sourceguard_v2_diagnostics.py
# Funktion: Diagnose der nativen Werkzeug-Injektion und Schemaablehnung prüfen.
# Version: 0.4.1

import json
import sys
import types
import unittest
from unittest.mock import patch
from test_sourceguard_v2_core import core, response, tools
from test_sourceguard_v2_web import web


class DiagnosticTests(unittest.IsolatedAsyncioTestCase):
    def test_missing_and_disabled(self):
        # Fehlende Werkzeuge von deaktivierten Werkzeuggruppen unterscheiden.
        info = core.tool_diagnostics(None, allow_web=True)
        self.assertEqual(info['injected_count'], 0)
        self.assertEqual(info['rejected']['fetch_url'], 'not_injected')
        self.assertEqual(info['rejected']['view_skill'], 'disabled_by_valve')
        info = core.tool_diagnostics(web('fetch_url', {}))
        self.assertEqual(info['injected_names'], ['fetch_url'])
        self.assertEqual(info['rejected']['fetch_url'], 'disabled_by_valve')
        self.assertEqual(info['accepted_names'], [])

    def test_rejection_reasons(self):
        # Jeden Ablehnungsgrund mit einem gezielt fehlerhaften Eintrag auslösen.
        for entry, reason in (
            (None, 'invalid_entry'), ({}, 'missing_callable'),
            ({'callable': lambda: None}, 'missing_schema'),
            ({'callable': lambda: None, 'spec': {'name': 'wrong'}}, 'schema_name_mismatch'),
            ({'callable': lambda: None, 'spec': {'name': 'fetch_url'}}, 'invalid_parameters'),
            ({'callable': lambda: None, 'spec': {'name': 'fetch_url', 'parameters': {'type': 'object', '$ref': '#'}}}, 'schema_ref_not_allowed'),
            ({'callable': lambda: None, 'spec': {'name': 'fetch_url', 'parameters': {'type': 'object', 'required': 7}}}, 'invalid_json_schema'),
        ):
            with self.subTest(reason=reason):
                info = core.tool_diagnostics({'fetch_url': entry}, allow_web=True)
                self.assertEqual(info['rejected']['fetch_url'], reason)
                self.assertEqual(info['accepted_names'], [])

    def test_accepted_and_no_payload(self):
        # Diagnose und Dispatcher müssen übereinstimmen; keine Nutzdaten ausgeben.
        supplied = web('fetch_url', {'content': 'CANARY_CONTENT'}) | tools(lambda **kw: {})
        supplied['fetch_url']['spec']['description'] = 'CANARY_SCHEMA'
        info = core.tool_diagnostics(supplied, allow_web=True)
        self.assertEqual(info['accepted_names'], ['fetch_url'])
        self.assertEqual(info['injected_count'], 2)
        self.assertEqual(info['rejected']['view_knowledge_file'], 'disabled_by_valve')
        self.assertNotIn('fetch_url', info['rejected'])
        self.assertNotIn('CANARY', json.dumps(info))

    async def test_pipe_inventory(self):
        # Die Diagnose im echten Pipe-Einstieg mit simulierter Plattform prüfen.
        class Users:
            @staticmethod
            def get_user_by_id(uid):
                return {'id': uid}

        async def generate(request, payload, auth_user):
            return response('Testantwort')

        fake = {name: types.ModuleType(name) for name in (
            'open_webui', 'open_webui.models', 'open_webui.models.users',
            'open_webui.utils', 'open_webui.utils.chat')}
        fake['open_webui.models.users'].Users = Users
        fake['open_webui.utils.chat'].generate_chat_completion = generate
        pipe = core.Pipe()
        pipe.valves.SYNTHETIC_DEV_ENABLED = True
        pipe.valves.ENABLE_WEB_TOOLS = True
        pipe.valves.SHOW_DIAGNOSTICS = True
        with patch.dict(sys.modules, fake):
            answer = await pipe.pipe({'model': 'pipe', 'messages': [{'role': 'user', 'content': 'Test'}]},
                                     __request__=object(), __user__={'id': 'test'},
                                     __tools__=web('fetch_url', {}))
        trace = json.loads(answer.split('```json\n')[-1].split('\n```')[0])
        self.assertEqual(trace['version'], '0.4.1')
        self.assertEqual(trace['available_tools'], ['fetch_url'])
        self.assertEqual(trace['tool_inventory']['accepted_names'], ['fetch_url'])
        self.assertEqual(trace['tool_calls'], 0)
