#!/usr/bin/env python3
"""Version the Magazine rules without replacing already published CSS."""
import argparse
import json

from build_layout_v1 import ROOT, SOURCE, digest, outputs as layout_v1_outputs

BASE = 'releases/contentful/layout-v2/lpbuilder-bridge.css'
BASE_SHA = 'deae561698e6afcb89deaf83dc98f929b1ed894bf3381d07b2252aba9d66b03c'
DEST = 'releases/contentful/layout-v3/lpbuilder-bridge.css'
MANIFEST = 'releases/contentful/layout-v3/manifest.json'
BEGIN = '/* BEGIN MAGAZINE PRESENTATION */'
END = '/* END MAGAZINE PRESENTATION */'


def outputs():
    for path, contents in layout_v1_outputs().items():
        if (ROOT / path).read_bytes() != contents:
            raise ValueError('Previous release changed: ' + path)
    base = (ROOT / BASE).read_bytes()
    if digest(base) != BASE_SHA:
        raise ValueError('layout-v2 must remain unchanged')
    source = (ROOT / SOURCE).read_bytes()
    start, end = BEGIN.encode(), END.encode()
    if source.count(start) != 1 or source.count(end) != 1:
        raise ValueError('Expected exactly one Magazine presentation block')
    begin_idx, end_idx = source.index(start), source.index(end)
    if end_idx <= begin_idx:
        raise ValueError('Magazine presentation markers are reversed')
    patch = source[begin_idx:end_idx + len(end)] + b'\n'
    css = base + b'\n' + patch
    manifest = {
        'release': 'contentful/layout-v3',
        'stylesheet': DEST,
        'sha256': digest(css),
        'bytes': len(css),
        'base': {'path': BASE, 'sha256': digest(base)},
        'magazinePresentationPatch': {'source': SOURCE, 'sha256': digest(patch)},
        'javascript': 'runtime/contentful/lpbuilder-runtime.js',
        'activation': 'Verify the published asset, review the renderer URL change, then validate Magazine and www in Sandbox before removing duplicate inline rules.',
    }
    return {DEST: css, MANIFEST: (json.dumps(manifest, indent=2) + '\n').encode()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    expected = outputs()
    check = parser.parse_args().check
    for path, data in expected.items():
        dest = ROOT / path
        if dest.exists() and dest.read_bytes() != data:
            raise SystemExit('Immutable release differs: ' + path)
        if check and not dest.is_file():
            raise SystemExit('Missing output: ' + path)
    if not check:
        for path, data in expected.items():
            dest = ROOT / path
            if not dest.exists():
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(data)
    print('layout-v3 verified; previous releases and protected runtime unchanged.')


if __name__ == '__main__':
    main()
