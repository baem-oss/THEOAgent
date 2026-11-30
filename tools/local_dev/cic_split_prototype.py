#!/usr/bin/env python3
"""CIC v1.4: reversibly split Books IV and VI for OpenWebUI read windows."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

# Editorial filenames/labels follow the title boundaries of the Vatican source.
# Subdivision within a title is technical, never a new legal subdivision.
TITLES = {
    4: [(834, 'Heiligungsdienst_allgemein'), (840, 'Sakramente_allgemein'),
        (849, 'Taufe'), (879, 'Firmung'), (897, 'Eucharistie'),
        (959, 'Sakrament_der_Busse'), (998, 'Krankensalbung'),
        (1008, 'Weihe'), (1055, 'Ehe'), (1166, 'Sakramentalien'),
        (1173, 'Stundengebet'), (1176, 'Kirchliches_Begraebnis'),
        (1186, 'Heiligen_Bilder_Reliquienverehrung'), (1191, 'Geluebde_und_Eid'),
        (1205, 'Heilige_Orte'), (1244, 'Heilige_Zeiten')],
    6: [(1311, 'Bestrafung_von_Straftaten'), (1313, 'Strafgesetz_und_Strafgebot'),
        (1321, 'Strafmittel_Subjekt'), (1331, 'Strafen_und_Massregelungen'),
        (1341, 'Strafverhaengung'), (1354, 'Straferlass_und_Verjaehrung'),
        (1364, 'Straftaten_Glaube_und_Einheit'),
        (1370, 'Straftaten_Autoritaet_und_Amt'), (1379, 'Straftaten_gegen_Sakramente'),
        (1390, 'Straftaten_Ruf_und_Faelschung'), (1392, 'Straftaten_besondere_Verpflichtungen'),
        (1397, 'Straftaten_Leben_Wuerde_Freiheit'), (1399, 'Allgemeine_Strafnorm')],
}
RANGES = {4: (834, 1253), 6: (1311, 1399)}
CANON = re.compile(r'^### Can\. (\d+)\*?$', re.M)
CONTEXT = re.compile(r'^(?:## |Originalquelle: ).*$', re.M)
MAX_LINES, MAX_CHARS = 100, 10000


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def split_book(text, book, sources):
    marks = list(CANON.finditer(text))
    lo, hi = RANGES[book]
    require([int(m[1]) for m in marks] == list(range(lo, hi + 1)), 'Canon sequence mismatch')
    expected_sources = {}
    for source in sources:
        for number in source['canons']:
            require(number not in expected_sources, 'Duplicate manifest Canon')
            expected_sources[number] = source['url']
    require(set(expected_sources) == set(range(lo, hi + 1)), 'Manifest coverage mismatch')
    starts, contexts = [], []
    heading = url = None
    for i, mark in enumerate(marks):
        begin = marks[i-1].end() if i else 0
        prefix = list(CONTEXT.finditer(text, begin, mark.start()))
        starts.append(prefix[0].start() if prefix else mark.start())
        for m in prefix:
            if m[0].startswith('## '):
                heading = m[0]
            else:
                url = m[0]
        require(heading and url, 'Missing original context')
        require(url == 'Originalquelle: ' + expected_sources[int(mark[1])], 'Source URL mismatch')
        contexts.append((heading, url))
    starts.append(len(text))
    header = text[:starts[0]]
    chunks = [text[starts[i]:starts[i+1]] for i in range(len(marks))]
    require(header + ''.join(chunks) == text, 'Input partition mismatch')
    files, entries = {}, []
    boundaries = TITLES[book] + [(hi + 1, '')]
    for (first, topic), (stop, _) in zip(boundaries, boundaries[1:]):
        i = first - lo
        limit = stop - lo
        while i < limit:
            def render(j):
                body = ''.join(chunks[i:j])
                # Preserve actual heading and page URL for continuations mid-page.
                context = '' if body.startswith('## ') else '\n\n'.join(contexts[i]) + '\n\n'
                meta = (f'Gliederungsbereich: {topic.replace("_", " ")} (Canones {first}–{stop-1}).\n'
                        f'Dieser Dateiausschnitt: Canones {lo+i}–{lo+j-1}. Technische Teilung.\n\n')
                prefix = header + meta + context
                return prefix + body, len(prefix)
            j = i + 1
            while j <= limit:
                output, offset = render(j)
                if len(output) > MAX_CHARS or len(output.split('\n')) > MAX_LINES:
                    break
                j += 1
            j -= 1
            require(j > i, 'A complete Canon does not fit the read window')
            # Prefer a chapter/source boundary when it does not waste most of a window.
            if j < limit:
                candidates = [k for k in range(i+1, j+1) if chunks[k].startswith('## ')]
                if candidates and candidates[-1] - i >= (j-i) / 2:
                    j = candidates[-1]
            output, offset = render(j)
            name = f'CIC_B{book:02d}_{lo+i:04d}-{lo+j-1:04d}_{topic}.md'
            require(name not in files, 'Duplicate filename')
            files[name] = output.encode('utf-8')
            entries.append({'file': name, 'first': lo+i, 'last': lo+j-1,
                            'lines': len(output.split('\n')), 'chars': len(output),
                            'prefix_chars': offset, 'sha256': sha(files[name])})
            i = j
    restored = header + ''.join(files[e['file']].decode('utf-8')[e['prefix_chars']:] for e in entries)
    require(restored == text, 'Lossless reconstruction failed')
    numbers = [int(m[1]) for e in entries for m in CANON.finditer(files[e['file']].decode('utf-8'))]
    require(numbers == list(range(lo, hi+1)), 'Output Canon sequence mismatch')
    require(all(e['lines'] <= MAX_LINES and e['chars'] <= MAX_CHARS for e in entries), 'Window limit exceeded')
    return files, entries, header


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path, help='CIC_MD_v1_4.zip')
    p.add_argument('output', type=Path, help='New prototype ZIP (must not exist)')
    args = p.parse_args()
    require(not args.output.exists(), 'Refusing to overwrite output')
    result = {'prototype': '1.0', 'input_sha256': sha(args.source.read_bytes()),
              'source_version': '1.4', 'max_lines': MAX_LINES, 'max_chars': MAX_CHARS,
              'scope': [4, 6], 'books': {}, 'warning': 'Technical repackaging only; legal currency not independently verified.'}
    files = {}
    with ZipFile(args.source) as z:
        require(z.testzip() is None, 'Source ZIP CRC failed')
        manifest = json.loads(z.read('CIC_MD/cic_manifest.json'))
        require(manifest['version'] == '1.4', 'Unexpected input version')
        for book in RANGES:
            raw = z.read(f'CIC_MD/CIC_Buch_{book:02d}.md')
            data, entries, header = split_book(raw.decode('utf-8'), book, manifest['books'][str(book)]['sources'])
            files.update(data)
            result['books'][str(book)] = {'source_sha256': sha(raw), 'source_header': header,
                'canons': sum(e['last']-e['first']+1 for e in entries), 'files': entries}
    with ZipFile(args.output, 'x', compression=ZIP_DEFLATED) as z:
        for name, raw in files.items():
            z.writestr('upload/' + name, raw)
        z.writestr('validation/manifest.json', json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    with ZipFile(args.output) as z:
        require(z.testzip() is None, 'Output ZIP CRC failed')
        for b in result['books'].values():
            restored = b['source_header']
            for e in b['files']:
                raw = z.read('upload/' + e['file'])
                require(sha(raw) == e['sha256'], 'Output hash mismatch')
                restored += raw.decode('utf-8')[e['prefix_chars']:]
            require(sha(restored.encode('utf-8')) == b['source_sha256'], 'ZIP reconstruction hash mismatch')
    for book, data in result['books'].items():
        print(f'Book {book}: PASS, {data["canons"]} Canones, {len(data["files"])} files, byte-identical reconstruction')
    print(f'PASS: {len(files)} files; ZIP CRC; source manifest; read limits; reconstruction SHA-256')


if __name__ == '__main__':
    main()
