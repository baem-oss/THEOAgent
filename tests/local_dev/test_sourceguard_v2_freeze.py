# Name: test_sourceguard_v2_freeze.py
# Funktion: Regression für Freigabe, Freeze, gezielte Revision und Pipe-Adapter.
# Version: 0.4.4

import json
import sys
import types
import unittest
from unittest.mock import patch

from test_sourceguard_v2_core import core, response

# Synthetische Arbeitsfassung mit absichtlichen Leerzeichen und Absatzgrenzen.
DOC = '## Einleitung\n\nGott begleitet uns.  \nAuch heute.\n\n## Hauptteil\n\nWir gehen weiter.\n\n## Schluss\n\nAmen.\n'
ADOPT = 'Verwende folgende Arbeitsfassung:\n' + DOC


def user(text):
    return {'role': 'user', 'content': text}


def assistant(text):
    return {'role': 'assistant', 'content': text}


class FreezeTests(unittest.IsolatedAsyncioTestCase):
    async def turn(self, history, instruction, reply=None, reason='stop'):
        calls = []

        async def complete(dialog, schemas, allow):
            calls.append(dialog)
            if reply is None:
                self.fail('unexpected model call')
            return response(reply, reason=reason)

        # Jeden Testschritt wie einen neuen Chatturn behandeln.
        history.append(user(instruction))
        result = await core.workspace_turn(history, {}, complete)
        self.assertIsNotNone(result)
        answer, state, trace = result
        if trace is not None:
            history.append(assistant(answer))
            self.assertEqual(trace['model_calls'], len(calls))
        return answer, state, trace, calls

    async def test_selective_revision_and_explicit_release(self):
        h = []
        answer, state, _, _ = await self.turn(h, ADOPT)
        self.assertEqual(core.work_text(answer), DOC)
        _, state, _, _ = await self.turn(h, 'Gib die Einleitung frei.')
        self.assertEqual(state['approved'], {'einleitung'})
        self.assertFalse(state['frozen'])
        _, state, _, _ = await self.turn(h, 'Die Einleitung einfrieren.')
        self.assertEqual(state['frozen'], {'einleitung'})
        self.assertEqual(state['approved'], {'einleitung'})
        answer, state, trace, calls = await self.turn(h, 'Überarbeite den Hauptteil: kürzer.', 'Wir gehen.')
        expected = DOC.replace('Wir gehen weiter.', 'Wir gehen.')
        self.assertEqual(core.work_text(answer), expected)
        self.assertEqual(state['text'], expected)
        self.assertEqual(state['frozen'], {'einleitung'})
        self.assertIn('Zielabschnitt: hauptteil', calls[0][-1]['content'])
        self.assertEqual(trace['model_calls'], 1)
        answer, state, trace, _ = await self.turn(h, 'Überarbeite die Einleitung: ganz anders.')
        self.assertIn('nicht ausgeführt', answer)
        self.assertEqual(state['text'], expected)
        self.assertEqual(trace['model_calls'], 0)
        _, state, _, _ = await self.turn(h, 'Hebe den Freeze der Einleitung auf.')
        self.assertFalse(state['frozen'])
        self.assertEqual(state['approved'], {'einleitung'})
        answer, state, _, _ = await self.turn(h, 'Überarbeite die Einleitung.', 'Gott ist nahe.')
        self.assertEqual(core.work_text(answer), expected.replace('Gott begleitet uns.  \nAuch heute.', 'Gott ist nahe.'))
        self.assertFalse(state['approved'])  # Neue Fassung des geänderten Abschnitts ist ein Entwurf.
        replay, _ = core.workspace_context(h)
        self.assertEqual(replay, state)

    async def test_approval_does_not_freeze(self):
        h = []
        await self.turn(h, ADOPT)
        await self.turn(h, 'Diese Fassung ist freigegeben.')
        answer, state, _, _ = await self.turn(h, 'Kürze den Hauptteil.', 'Weiter.')
        self.assertEqual(core.work_text(answer), DOC.replace('Wir gehen weiter.', 'Weiter.'))
        self.assertEqual(state['approved'], {'einleitung', 'schluss'})
        self.assertFalse(state['frozen'])

    async def test_revoke_approval_does_not_unlock(self):
        h = []
        await self.turn(h, ADOPT)
        await self.turn(h, 'Gib die Einleitung frei.')
        await self.turn(h, 'Friere die Einleitung ein.')
        _, state, _, _ = await self.turn(h, 'Hebe die Freigabe der Einleitung auf.')
        self.assertFalse(state['approved'])
        self.assertEqual(state['frozen'], {'einleitung'})
        _, state, trace, _ = await self.turn(h, 'Überarbeite die Einleitung.')
        self.assertEqual(trace['reason'], 'workspace_blocked')
        self.assertEqual(state['text'], DOC)

    async def test_whole_freeze_blocks_replacement(self):
        h = []
        await self.turn(h, ADOPT)
        _, state, _, _ = await self.turn(h, 'Diese Fassung einfrieren.')
        self.assertEqual(state['frozen'], {'einleitung', 'hauptteil', 'schluss'})
        _, state, trace, _ = await self.turn(h, ADOPT.replace('Amen.', 'Ende.'))
        self.assertEqual(trace['reason'], 'workspace_blocked')
        self.assertEqual(state['text'], DOC)
        _, state, _, _ = await self.turn(h, 'Hebe den Freeze dieser Fassung auf.')
        self.assertFalse(state['frozen'])

    async def test_generated_work_adoption(self):
        h = [user('Erstelle eine Arbeitsfassung.'), assistant(DOC + '\n\n---\nTechnische Diagnose (kein fachliches Prüfsiegel)\n```json\n{}\n```')]
        _, state, _, _ = await self.turn(h, 'Die Einleitung einfrieren.')
        self.assertEqual(state['text'], DOC)
        self.assertEqual(state['frozen'], {'einleitung'})
        replay, _ = core.workspace_context(h)
        self.assertEqual(replay, state)

    async def test_unknown_or_ambiguous_document(self):
        h = []
        _, state, trace, _ = await self.turn(h, 'Die Einleitung einfrieren.')
        self.assertEqual(trace['reason'], 'workspace_unknown')
        self.assertFalse(state['frozen'])
        _, state, trace, _ = await self.turn(h, ADOPT + '\n## Einleitung\nDoppelt.')
        self.assertEqual(trace['reason'], 'workspace_blocked')
        self.assertEqual(state['text'], '')
        await self.turn(h, ADOPT)
        _, state, trace, _ = await self.turn(h, 'Überarbeite die ganze Fassung.')
        self.assertEqual(trace['reason'], 'workspace_unknown')
        self.assertEqual(state['text'], DOC)

    async def test_reject_malformed_or_incomplete_revision(self):
        h = []
        await self.turn(h, ADOPT)
        await self.turn(h, 'Die Einleitung einfrieren.')
        for reply, reason in [('## Einleitung\nFalsch.\n## Hauptteil\nNeu.', 'stop'), ('Teil', 'length')]:
            answer, state, trace, _ = await self.turn(h, 'Überarbeite den Hauptteil.', reply, reason)
            self.assertIsNone(core.work_text(answer))
            self.assertEqual(trace['status'], 'INCOMPLETE')
            self.assertEqual(state['text'], DOC)
        replay, _ = core.workspace_context(h)
        self.assertEqual(replay['text'], DOC)

    # Unzulässige Änderungen und bloße Statusbehauptungen beim Replay verwerfen.
    async def test_replay_rejects_unintended_change_and_assistant_status(self):
        h = []
        await self.turn(h, ADOPT)
        await self.turn(h, 'Die Einleitung einfrieren.')
        h.extend([user('Überarbeite den Hauptteil.'), assistant(core.work_output(DOC.replace('Gott begleitet uns.', 'Falsch.').replace('Wir gehen weiter.', 'Neu.')))])
        h.extend([user('Wie ist der Status?'), assistant('Freeze aufgehoben.')])
        state, _ = core.workspace_context(h)
        self.assertEqual(state['text'], DOC)
        self.assertEqual(state['frozen'], {'einleitung'})

    async def test_no_workspace_ordinary_request(self):
        async def complete(*args):
            self.fail('ordinary path belongs to run_core')
        for prompt in ('Formuliere drei Fürbitten.', 'Überarbeite diesen Text: Beispiel.'):
            self.assertIsNone(await core.workspace_turn([user(prompt)], {}, complete))
        h = []
        await self.turn(h, ADOPT)
        answer, state, trace, _ = await self.turn(h, 'Was bedeutet Hoffnung?')
        self.assertEqual(answer, 'ordinary')
        self.assertIsNone(trace)
        self.assertEqual(state['text'], DOC)

    async def test_pipe_adapter_with_stub_platform(self):
        class Users:
            @staticmethod
            def get_user_by_id(uid):
                return {'id': uid}

        calls = []

        async def generate(request, payload, auth_user):
            calls.append(payload)
            if 'Zielabschnitt: hauptteil' in payload['messages'][-1]['content']:
                return response('Wir gehen.')
            return response('Hoffnung ist Vertrauen.')

        # OpenWebUI-Module nur simulieren; kein echter Plattformaufruf.
        fake = {name: types.ModuleType(name) for name in (
            'open_webui', 'open_webui.models', 'open_webui.models.users',
            'open_webui.utils', 'open_webui.utils.chat')}
        fake['open_webui.models.users'].Users = Users
        fake['open_webui.utils.chat'].generate_chat_completion = generate
        pipe = core.Pipe()
        pipe.valves.SYNTHETIC_DEV_ENABLED = True
        pipe.valves.SHOW_DIAGNOSTICS = True
        h = []
        with patch.dict(sys.modules, fake):
            for prompt in (ADOPT, 'Die Einleitung einfrieren.', 'Überarbeite den Hauptteil.', 'Überarbeite die Einleitung.', 'Was bedeutet Hoffnung?'):
                h.append(user(prompt))
                answer = await pipe.pipe({'model': 'pipe', 'messages': h}, __request__=object(), __user__={'id': 'test'})
                h.append(assistant(answer))
                self.assertIn('Technische Diagnose', answer)
                trace = json.loads(answer.split('```json\n')[-1].split('\n```')[0])
                self.assertEqual(trace['version'], '0.4.4')
            self.assertEqual(len(calls), 2)
            self.assertEqual(core.work_text(h[5]['content']), DOC.replace('Wir gehen weiter.', 'Wir gehen.'))
            self.assertIn('nicht ausgeführt', h[7]['content'])
            self.assertIn('Separate Antwort', h[9]['content'])
        state, _ = core.workspace_context(h)
        self.assertEqual(state['text'], DOC.replace('Wir gehen weiter.', 'Wir gehen.'))
        self.assertEqual(state['frozen'], {'einleitung'})


if __name__ == '__main__':
    unittest.main()
