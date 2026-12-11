"""Rebuild the offline page using its already-embedded horse images."""

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAGE = ROOT / 'index.html'
SOURCE = ROOT / 'source.html'
IMAGE = re.compile(rb'data:image/webp;base64,[A-Za-z0-9+/]+={0,2}')
SLOT = re.compile(rb'\{\{WEBP_([1-9])\}\}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--check', action='store_true', help='verify index.html without writing')
    mode.add_argument('--output', type=Path, help='write to a separate file instead')
    args = parser.parse_args()

    current = PAGE.read_bytes()
    template = SOURCE.read_bytes()
    images = IMAGE.findall(current)
    expected_slots = [str(i).encode('ascii') for i in range(1, 10)]
    if len(images) != len(expected_slots) or SLOT.findall(template) != expected_slots:
        parser.exit(1, 'Expected nine embedded images and their source slots in order.\n')
    rebuilt = SLOT.sub(lambda match: images[int(match[1]) - 1], template)

    if args.check:
        if rebuilt != current:
            parser.exit(1, 'index.html is out of sync; run python3 build.py.\n')
        print('index.html matches source.html byte for byte.')
    else:
        target = args.output or PAGE
        if target.resolve() == SOURCE:
            parser.error('output cannot overwrite source.html')
        target.write_bytes(rebuilt)
        print(f'Built {target.name}.')


if __name__ == '__main__':
    main()
