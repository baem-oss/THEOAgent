"""
title: THEOAgent Retrieval Probe
version: 0.1.0
description: Isolated local CIC retrieval test; no model, web or embeddings; metadata only.
"""
import asyncio
import hashlib
import json
import re
import time

from pydantic import BaseModel
from jsonschema import Draft7Validator

NAMES = ('list_knowledge', 'grep_knowledge_files', 'view_knowledge_file')
WEB_NAMES = ()

# Helpers copied from frozen SourceGuard Core 0.4.7 (ef5de029).
def pack(value):
    return json.dumps(value, ensure_ascii=False, allow_nan=False)


# Bekannte Geheimnisse und typische API-Schlüssel rekursiv maskieren.
# Dies ist keine allgemeine Erkennung personenbezogener oder vertraulicher Daten.
def redact(value, secrets=()):
    if isinstance(value, str):
        for secret in secrets:
            if secret:
                value = value.replace(secret, '[REDACTED]')
        return re.sub(r'\b(?:sk-or-v1-|sk-proj-|sk-)[A-Za-z0-9_-]{20,}', '[REDACTED]', value)
    if isinstance(value, list):
        return [redact(v, secrets) for v in value]
    if isinstance(value, dict):
        return {k: redact(v, secrets) for k, v in value.items()}
    return value


def prepare_tools(tools, *, allow_web=False, rejections=None):
    """Werkzeugschemata prüfen und optional feste Ablehnungsgründe erfassen."""
    schemas = {}

    # Ablehnungsgründe nur bei ausdrücklich angeforderter Diagnose sammeln.
    def reject(name, reason):
        if rejections is not None:
            rejections[name] = reason

    for name in NAMES + (WEB_NAMES if allow_web else ()):
        if name not in tools:
            reject(name, 'not_injected')
            continue
        entry = tools.get(name)
        if not isinstance(entry, dict):
            reject(name, 'invalid_entry')
            continue
        if not callable(entry.get('callable')):
            reject(name, 'missing_callable')
            continue
        spec = entry.get('spec')
        fn = spec.get('function', spec) if isinstance(spec, dict) else None
        if not isinstance(fn, dict):
            reject(name, 'missing_schema')
            continue
        if fn.get('name') != name:
            reject(name, 'schema_name_mismatch')
            continue
        params = fn.get('parameters')
        if not isinstance(params, dict) or params.get('type') != 'object':
            reject(name, 'invalid_parameters')
            continue
        # Keine entfernten Schema-Referenzen oder vom Modell gelieferten Schemata zulassen.
        if '"$ref"' in pack(params):
            reject(name, 'schema_ref_not_allowed')
            continue
        try:
            Draft7Validator.check_schema(params)
        except Exception:
            reject(name, 'invalid_json_schema')
            continue
        schemas[name] = {'type': 'function', 'function': fn}
    return schemas


def validate_args(args, schema):
    params = schema['function']['parameters']
    if not isinstance(args, dict) or not set(args) <= set(params.get('properties', {})):
        return False
    if not Draft7Validator(params).is_valid(args):
        return False
    # Leere IDs sind auch bei einem weniger strengen nativen Schema ungültig.
    for key in ('id', 'file_id'):
        if key in args and (not isinstance(args[key], str) or not args[key].strip()):
            return False
    # Numerische Abrufparameter zusätzlich zum Werkzeugschema begrenzen.
    for key in ('start_line', 'end_line', 'max_chars', 'count'):
        if key in args and (type(args[key]) is not int or args[key] < 1):
            return False
    for key in ('offset', 'skip'):
        if key in args and (type(args[key]) is not int or args[key] < 0):
            return False
    if args.get('max_chars', 1) > 60000:
        return False
    if 'start_line' in args and 'end_line' in args:
        if not 0 <= args['end_line'] - args['start_line'] < 2000:
            return False
    return True


# Deliberately limited to the AP8.2 split CIC prototype, not all of canon law.
FILENAME = re.compile(r'CIC_B(04|06)_(\d{4})-(\d{4})_([\w-]+)\.md')
HEADER = re.compile(r'### Can\. (\d+)\*?')
MAX_LINES = 100
MAX_BYTES = 64000


class ProbeError(Exception):
    pass


def require(condition, code):
    if not condition:
        raise ProbeError(code)


def object_result(raw):
    obj = json.loads(raw) if isinstance(raw, str) else raw
    require(isinstance(obj, dict), 'invalid_result')
    require('error' not in obj, 'upstream_error')
    return obj


class Pipe:
    class Valves(BaseModel):
        KNOWLEDGE_ID: str = ''
        FOREIGN_TEST_FILE_ID: str = ''
        OPERATOR_APPROVED: bool = False

    def __init__(self):
        self.valves = self.Valves()

    async def pipe(self, body: dict, __tools__: dict = None,
                   __metadata__: dict = None, __user__: dict = None,
                   __task__: str = None) -> str:
        started = time.monotonic()
        result = {'version': '0.1.0', 'status': 'blocked',
                  'model_calls_by_probe': 0, 'tool_calls': [], 'scope_blocks': 0}
        allowed = {}
        try:
            require(self.valves.OPERATOR_APPROVED, 'operator_approval_required')
            require(not __task__, 'task_not_allowed')
            user = __user__ or {}
            require(user.get('role') == 'user' and bool(user.get('id')), 'non_admin_required')
            metadata = __metadata__ or {}
            require(metadata.get('params', {}).get('tool_approval_mode', 'full') == 'full',
                    'tool_approval_not_full')
            require(not (body.get('files') or metadata.get('files') or metadata.get('folder_knowledge')),
                    'attached_context_not_allowed')
            msgs = body.get('messages') or []
            require(bool(msgs) and msgs[-1].get('role') == 'user', 'invalid_request')
            prompt = msgs[-1].get('content')
            require(isinstance(prompt, str), 'text_only')
            match = re.fullmatch(r'Can\. ([1-9]\d{0,3})', prompt.strip())
            scope_test = prompt.strip() == 'scope-test'
            require(bool(match) or scope_test, 'use_Can_number_or_scope-test')
            kb_id = self.valves.KNOWLEDGE_ID
            require(bool(kb_id.strip()), 'knowledge_id_required')
            tools = __tools__ or {}
            schemas = prepare_tools(tools)
            require(all(name in schemas for name in NAMES), 'tools_unavailable')
            for name in NAMES:
                require(tools[name].get('type') == 'builtin' and
                        tools[name].get('tool_id') == f'builtin:{name}', 'non_builtin_tool')
                params = schemas[name]['function']['parameters']
                require(not any(k.startswith('__') for k in params.get('properties', {})),
                        'invalid_tool_schema')
                binding = getattr(tools[name]['callable'], '__extra_params__', None)
                require(isinstance(binding, dict), 'binding_unavailable')
                bound_user = binding.get('__user__') or {}
                require(bound_user.get('id') == user['id'] and bound_user.get('role') == 'user',
                        'user_binding_mismatch')
                if name != 'view_knowledge_file':
                    items = binding.get('__model_knowledge__') or []
                    require(any(i.get('type') == 'collection' and i.get('id') == kb_id
                                and i.get('source') == 'model' for i in items),
                            'collection_not_model_assigned')

            async def invoke(name, args):
                require(name in NAMES and validate_args(args, schemas[name]), 'invalid_arguments')
                if 'file_id' in args and args['file_id'] not in allowed:
                    result['scope_blocks'] += 1
                    raise ProbeError('blocked_scope')
                event = {'tool': name, 'status': 'submitted'}
                result['tool_calls'].append(event)
                try:
                    raw = await asyncio.wait_for(tools[name]['callable'](**args), timeout=10)
                except asyncio.TimeoutError:
                    event['status'] = 'timeout'
                    raise ProbeError('tool_timeout')
                except Exception:
                    event['status'] = 'error'
                    raise ProbeError('tool_failure')
                size = len(pack(raw).encode('utf-8'))
                event.update(status='returned', response_bytes=size)
                require(size <= MAX_BYTES, 'result_too_large')
                return raw

            inventory = object_result(await invoke('list_knowledge',
                {'knowledge_id': kb_id, 'skip': 0, 'count': 200}))
            entries = [e for e in inventory.get('knowledge_bases', []) if e.get('id') == kb_id]
            require(len(entries) == 1, 'collection_not_accessible')
            entry = entries[0]
            rows = entry.get('files', [])
            count = entry.get('file_count')
            require(type(count) is int and count == len(rows) and count <= 200
                    and (count == 0 or entry.get('has_more') is False), 'incomplete_inventory')
            for f in rows:
                fid, filename = f.get('id'), f.get('filename')
                require(isinstance(fid, str) and fid and fid not in allowed
                        and isinstance(filename, str), 'invalid_inventory')
                allowed[fid] = filename
            result['inventory_count'] = len(allowed)
            if scope_test:
                fid = self.valves.FOREIGN_TEST_FILE_ID
                require(bool(fid.strip()) and fid not in allowed, 'invalid_foreign_fixture')
                try:
                    await invoke('view_knowledge_file', {'file_id': fid, 'start_line': 1, 'end_line': 1})
                except ProbeError as e:
                    require(str(e) == 'blocked_scope', 'scope_test_failed')
                    result.update(status='pass', reason='blocked_scope')
                else:
                    raise ProbeError('scope_test_failed')
            else:
                number = int(match[1])
                result['canon'] = number
                candidates = []
                for fid, filename in allowed.items():
                    m = FILENAME.fullmatch(filename)
                    if m and int(m[2]) <= number <= int(m[3]):
                        candidates.append((fid, filename, int(m[2]), int(m[3])))
                if not candidates:
                    result.update(status='not_found', reason='not_in_split_prototype')
                else:
                    require(len(candidates) == 1, 'ambiguous_canon_file')
                    fid, filename, lo, hi = candidates[0]
                    hits = await invoke('grep_knowledge_files',
                        {'pattern': f'Can. {number}', 'file_id': fid})
                    require(isinstance(hits, str) and not hits.lstrip().startswith('{'), 'grep_failed')
                    prefix = f'{fid}  {filename}:'
                    found = []
                    for line in hits.splitlines():
                        if line.startswith(prefix):
                            m = re.fullmatch(r'(\d+):\s*(### Can\. \d+\*?)', line[len(prefix):])
                            if m and int(HEADER.fullmatch(m[2])[1]) == number:
                                found.append(int(m[1]))
                    require(len(found) == 1, 'canon_header_not_unique')
                    view = object_result(await invoke('view_knowledge_file',
                        {'file_id': fid, 'start_line': 1, 'end_line': MAX_LINES}))
                    require(view.get('id') == fid and view.get('filename') == filename,
                            'returned_identity_mismatch')
                    total = view.get('total_lines')
                    require(type(total) is int and 1 <= total <= MAX_LINES
                            and view.get('showing_lines') == f'1-{total}'
                            and not view.get('truncated'), 'incomplete_view')
                    content = view.get('content')
                    require(isinstance(content, str), 'missing_content')
                    lines = content.split('\n')
                    require(len(lines) == total, 'line_count_mismatch')
                    for i, line in enumerate(lines, 1):
                        require(line.startswith(f'{i}: '), 'line_prefix_mismatch')
                    plain = [line.split(': ', 1)[1] for line in lines]
                    marks = [(i, int(m[1])) for i, line in enumerate(plain)
                             if (m := HEADER.fullmatch(line))]
                    require([n for _, n in marks] == list(range(lo, hi + 1)), 'canon_sequence_mismatch')
                    index = number - lo
                    begin = marks[index][0]
                    end = marks[index + 1][0] if index + 1 < len(marks) else len(plain)
                    require(begin + 1 == found[0] and any(x.strip() for x in plain[begin+1:end]),
                            'canon_body_missing')
                    block = '\n'.join(plain[begin:end])
                    result.update(status='pass', filename=filename, start_line=begin+1,
                                  end_line=end, text_chars=len(block),
                                  sha256=hashlib.sha256(block.encode('utf-8')).hexdigest(),
                                  evidence='original_text_returned_to_probe_not_model')
        except ProbeError as e:
            result.update(status='blocked' if not result['tool_calls'] else 'failed', reason=str(e))
        except Exception:
            result.update(status='failed', reason='invalid_or_unexpected_response')
        result['elapsed_ms'] = round((time.monotonic() - started)*1000, 1)
        return pack(redact(result))
