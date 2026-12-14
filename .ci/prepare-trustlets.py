"""Extract exact R890 JZG3 donor's /tee; record a donor-bound reference manifest."""
from pathlib import Path
import hashlib
import re
import subprocess
import sys

vendor, builder = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
out = builder / 'work/donor'
out.mkdir(parents=True, exist_ok=True)
subprocess.run(['debugfs', '-R', f'rdump /tee {out}', str(vendor)], check=True)
tee = out / 'tee'
expected = set(re.findall(r'^bind \S+ (\S+)$', (builder / 'overlay/overlay.d/sbin/tee-jzg3.sh').read_text(), re.M))
actual = {str(p.relative_to(tee)) for p in tee.rglob('*') if p.is_file()}
assert expected == actual, {'missing': sorted(expected-actual), 'unexpected': sorted(actual-expected)}
lines = []
for name in sorted(expected):
    data = (tee/name).read_bytes()
    assert data, name
    lines.append(f'{hashlib.sha256(data).hexdigest()}  {name}\n')
manifest = builder / 'overlay/trustlets-R890XXS2JZG3.sha256'
manifest.write_text(''.join(lines))
print(manifest.read_text())
