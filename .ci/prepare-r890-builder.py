"""Adapt the pinned upstream firmware builder; fail on upstream drift."""
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve()
p = root / 'build.sh'
s = p.read_text()
def replace(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new)
replace('    R860) DEFCONFIG=', '    R890) DEFCONFIG=r890_defconfig PANEL_SIZE=450x450 work_default=$here/work ;;\n    R860) DEFCONFIG=')
replace('TRUSTLET_SUMS=$here/overlay/trustlets-${MODEL}XXS2JZG3.sha256',
        'TRUSTLET_SUMS=${TRUSTLET_SUMS:-$here/overlay/trustlets-${MODEL}XXS2JZG3.sha256}')
p.write_text(s)
(root / 'kernel/source.txt').write_text(
    'R890 https://github.com/idostuffoncloudflare/gw4-kernel-4.19.git r890-port 67e5f8d559bf5777799e6c888b6d4b231f48bba8\n')
# Modern host dtc may reconstruct labels from __symbols__; upstream's
# strict patcher expects the label-free output of kernel dtc 1.5.
p = root / 'scripts/patch-dts.py'
s = p.read_text().replace('    dts = open(src).read()',
    '    dts = open(src).read()\n    dts = re.sub(r"(?m)^(\\s*)[A-Za-z_][A-Za-z0-9_]*: ", r"\\1", dts)')
p.write_text(s)
print('Prepared R890 target, fork source pin, stock R890 DTB/DTBO and trustlet manifest override')
