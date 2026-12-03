#!/usr/bin/env python3
"""Build layout-v1 with the approved Magazine-only extension; preserve protected assets."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BASE = 'runtime/contentful/lpbuilder-bridge.css'
SOURCE = 'modules/contentful-runtime/lpbuilder-bridge.css'
DEST = 'releases/contentful/layout-v1/lpbuilder-bridge.css'
MANIFEST = 'releases/contentful/layout-v1/manifest.json'
BEGIN = '/* BEGIN GENERATED CONTENT FACTORY LAYOUT */'
END = '/* END GENERATED CONTENT FACTORY LAYOUT */'
MAGAZINE_BEGIN = '/* BEGIN MAGAZINE PRESENTATION */'
MAGAZINE_END = '/* END MAGAZINE PRESENTATION */'
BASELINE_SHA = '923d6924375d34e9045761d9e9ce6557a27eefa28e00c2e6290c2cb282c657d0'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def outputs():
    lock = json.loads((ROOT / 'runtime-lock.json').read_text())
    for entry in lock['files']:
        raw = (ROOT / entry['path']).read_bytes()
        if len(raw) != entry['bytes'] or digest(raw) != entry['sha256']:
            raise ValueError('Protected runtime changed: ' + entry['path'])
    base = (ROOT / BASE).read_bytes()
    source = (ROOT / SOURCE).read_text()
    if source.count(BEGIN) != 1 or source.count(END) != 1:
        raise ValueError('Expected exactly one generated layout block')
    patch = (BEGIN + source.split(BEGIN, 1)[1].split(END, 1)[0] + END + '\n').encode()
    css = base + b'\n/* Contentful layout-v1: protected bridge plus layout alignment only. */\n' + patch
    if digest(css) != BASELINE_SHA:
        raise ValueError('The pre-Magazine layout-v1 baseline must remain byte-identical')
    if source.count(MAGAZINE_BEGIN) != 1 or source.count(MAGAZINE_END) != 1:
        raise ValueError('Expected exactly one Magazine presentation block')
    start, end = source.index(MAGAZINE_BEGIN), source.index(MAGAZINE_END)
    if end <= start:
        raise ValueError('Magazine presentation markers are reversed')
    magazine_patch = (source[start:end + len(MAGAZINE_END)] + '\n').encode()
    css += b'\n' + magazine_patch
    manifest = {
        'release': 'contentful/layout-v1',
        'stylesheet': DEST,
        'sha256': digest(css),
        'bytes': len(css),
        'base': {'path': BASE, 'sha256': digest(base)},
        'layoutPatch': {'source': SOURCE, 'sha256': digest(patch)},
        'magazinePresentationPatch': {'source': SOURCE, 'sha256': digest(magazine_patch), 'previousStylesheetSha256': BASELINE_SHA},
        'layout': json.loads((ROOT / 'modules/layout.json').read_text()),
        'javascript': 'runtime/contentful/lpbuilder-runtime.js',
        'activation': 'This approved Magazine-only extension keeps the existing renderer URL. Verify the served bytes and Sandbox pages before removing inline duplicates.',
    }
    return {DEST: css, MANIFEST: (json.dumps(manifest, indent=2) + '\n').encode()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    expected = outputs()
    drift = [path for path, raw in expected.items() if not (ROOT / path).is_file() or (ROOT / path).read_bytes() != raw]
    if args.check and drift:
        raise SystemExit('Layout release drift: ' + ', '.join(drift))
    if not args.check:
        for path in drift:
            if (ROOT / path).exists():
                raise SystemExit('Immutable release already exists; create a new version: ' + path)
        for path in drift:
            (ROOT / path).parent.mkdir(parents=True, exist_ok=True)
            (ROOT / path).write_bytes(expected[path])
    print(('Checked' if args.check else 'Built') + ' layout-v1; all protected assets retained; no renderer deployment.')


if __name__ == '__main__':
    main()
