"""Static validation only: this does not establish on-watch compatibility."""
from pathlib import Path
import struct
import subprocess
import sys
import tempfile

b = Path(sys.argv[1]).resolve()
w = b / 'work'
images = w / 'images'
limits = {'boot':37748736, 'dtbo':8388608, 'vbmeta':524288, 'vbmeta_system':524288}
for name, size in limits.items():
    assert (images/f'{name}.img').stat().st_size == size, (name, size)
for name in ['super', 'metadata', 'userdata']:
    assert (w/f'fw/{name}.img').stat().st_size > 0
config = (w/'out/.config').read_text()
for line in ['CONFIG_SENSORS_SSP_WISE=y', 'CONFIG_SENSORS_SSP_HALLIC_SENSOR=y', 'CONFIG_BCMDHD=m', 'CONFIG_LCD_CLASS_DEVICE=m']:
    assert line in config, line
for opt in ['UH', 'RKP', 'KDP']:
    assert f'CONFIG_{opt}=y' not in config

def run(*args, **kw):
    return subprocess.run(list(map(str,args)), check=True, **kw)
def prop(dtb, path, name):
    return subprocess.check_output(['fdtget',str(dtb),path,name],text=True).strip()

with tempfile.TemporaryDirectory() as t:
    t=Path(t)
    run(b/'tools/magiskboot', 'unpack', images/'boot.img', cwd=t)
    r=subprocess.run([str(b/'tools/magiskboot'),'cpio','ramdisk.cpio','test'],cwd=t)
    assert r.returncode == 1, 'Missing Magisk ramdisk'
    for member in ['overlay.d/sbin/kmod-ifxdhd.ko','overlay.d/sbin/kmod-lcd.ko','overlay.d/tee-jzg3.rc']:
        run(b/'tools/magiskboot','cpio','ramdisk.cpio',f'exists {member}',cwd=t)
    section=(t/'dtb').read_bytes()
    magic,total,hdr,entry_size,count,entries=struct.unpack_from('>6I',section)
    assert (magic,hdr,entry_size,count,entries)==(0xd7b7ab1e,32,32,1,32)
    size,offset=struct.unpack_from('>2I',section,32)
    assert offset+size==total
    dtb=t/'base.dtb';dtb.write_bytes(section[offset:offset+size])
    for label in ['log_first','log_kevents_small']:
        assert prop(dtb,'/__symbols__',label).endswith('/'+label)
    assert prop(dtb,'/exynos-cpupm','compatible')=='samsung,exynos-cpupm'
    assert prop(dtb,'/cpus/cpu@0001','reg')=='0 256'
    table=(images/'dtbo.img').read_bytes()
    magic,total,hdr,es,count,entries,page,version=struct.unpack_from('>8I',table)
    assert (magic,hdr,es,entries,page,version)==(0xd7b7ab1e,32,32,32,2048,0)
    assert 1 <= count <= 32
    original=(w/'fw/dtbo.img').read_bytes()
    assert table[:total]==original[:total], 'DTBO differs from the exact R890 firmware'
    assert not any(table[total:]), 'Unexpected DTBO footer'
    expected=0
    for i in range(count):
        size,offset,id,rev,start,end,_,_=struct.unpack_from('>8I',table,entries+i*es)
        assert start==expected and start<=end<=255 and offset+size<=total
        expected=end+1
        overlay=t/f'{i}.dtbo';overlay.write_bytes(table[offset:offset+size])
        merged=t/f'{i}.dtb'
        run('fdtoverlay','-i',dtb,'-o',merged,overlay)
        assert 'WISEBL' in prop(merged,'/','model'), 'Wrong board overlay'
        assert prop(merged,'/cpus/cpu@0001','reg')=='0 256'
    assert expected > 15
print('Validated image sizes, R890 configuration, Magisk/module overlay, rev2 base DTB and all stock R890 DTBO entries')
