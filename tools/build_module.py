"""Build the verified F62 animation variant from a locally obtained archive."""
import argparse
import copy
import hashlib
import io
from pathlib import Path
import zipfile

EXPECTED = '5b7cff9a8451bfe83218d49a80b9983f010fa99657508255e5752f86e870866a'
ORIGINAL = b'1080 1080 60\nc 1 0 part0\nc 0 0 part1\nc 1 0 part2\n'
OPTIMIZED = ORIGINAL.replace(b'\nc ', b'\np ')
ROOT = Path(__file__).resolve().parents[1]

def build(source):
    if hashlib.sha256(source).hexdigest() != EXPECTED:
        raise ValueError('Unsupported input: expected the exact tested Infinity-X archive.')
    out = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(source)) as src, zipfile.ZipFile(out, 'w', compression=zipfile.ZIP_STORED) as dst:
        if src.testzip() or src.read('desc.txt') != ORIGINAL:
            raise ValueError('Invalid animation archive')
        for item in src.infolist():
            data = OPTIMIZED if item.filename == 'desc.txt' else src.read(item)
            entry = copy.copy(item)
            entry.compress_type = zipfile.ZIP_STORED
            dst.writestr(entry, data)
    result = io.BytesIO()
    with zipfile.ZipFile(result, 'w', compression=zipfile.ZIP_DEFLATED) as module:
        metadata = (ROOT / 'module/module.prop').read_text(encoding='utf-8')
        for name, payload in (
            ('module.prop', metadata.encode('utf-8')),
            ('system/media/bootanimation.zip', out.getvalue()),
        ):
            entry = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            module.writestr(entry, payload)
    return result.getvalue()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('--output', type=Path, default=Path('dist/boot_animation_optimization_ksu.zip'))
    args = parser.parse_args()
    try:
        data = build(args.source.read_bytes())
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open('xb') as f:
            f.write(data)
    except (OSError, ValueError, zipfile.BadZipFile) as exc:
        parser.exit(1, f'Error: {exc}\n')
    print(f'{args.output}: {hashlib.sha256(data).hexdigest()}')

if __name__ == '__main__':
    main()
