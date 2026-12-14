"""Build Samsung dt_table entries from R890 revision overlays, validate ranges."""
from pathlib import Path
import struct
import subprocess
import sys

source, out, limit = Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3])
revisions = ['00', '01', '02', '03', '10', '11', '15']
entries, blobs, offset, expected = [], [], 32 + 32 * len(revisions), 0
for rev in revisions:
    p = source / f'exynos5515-wisebl_na_open_{rev}.dtbo'
    data = p.read_bytes()
    assert struct.unpack_from('>I', data)[0] == 0xd00dfeed
    assert struct.unpack_from('>I', data, 4)[0] == len(data)
    def prop(name):
        return int(subprocess.check_output(['fdtget', '-t', 'u', str(p), '/', name], text=True).strip())
    start, end = prop('dtbo-hw_rev'), prop('dtbo-hw_rev_end')
    assert start == expected and start <= end <= 255, (start, end, expected)
    entries.append(struct.pack('>8I', len(data), offset, 0, 0, start, end, 0, 0))
    blobs.append(data)
    offset += len(data)
    expected = end + 1
assert expected == 256
assert offset <= limit
header = struct.pack('>8I', 0xd7b7ab1e, offset, 32, 32, len(entries), 32, 2048, 0)
with out.open('wb') as f:
    f.write(header + b''.join(entries) + b''.join(blobs))
    f.truncate(limit)
print('R890 DTBO: 7 non-overlapping entries cover revisions 0–255; table bytes', offset)
