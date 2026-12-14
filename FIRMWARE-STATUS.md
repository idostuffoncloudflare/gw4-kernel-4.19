# Experimental SM-R890 One UI 6 port

This bundle assembles R890XXU1IYI1 userspace with the R890 kernel configuration,
matching stock R890 revision overlays, bootloader-rev2 DTB adaptations and trustlets from
R890XXS2JZG3. It is not an official R890 firmware release or a hardware-tested
port. Building and static validation do not prove bootability.

The kernel is built with the original AOSP Clang toolchain in Podman, including
Wi-Fi and LCD modules. Magisk v31.1 and the newer trustlets are included in the
ramdisk overlay. DTBO is taken from the exact R890 One UI 6 AP and validated against the patched base DTB.

No flashing occurs in CI. Images include metadata and factory userdata; these
are not a data-preserving upgrade. Do not install from this README alone.
The R890 JZG3 PIT confirms the boot/DTBO/vbmeta/metadata/super sizes used
by the builder and identifies partition 33 as CACHE, consistent with the
Magisk pre-init setting mmcblk0p33. Live block-device mapping and userdata
capacity still need device verification. See R890-PARTITIONS.json. Boot,
Wi-Fi, Bluetooth, display, touchscreen, rotating bezel, sensors, audio,
charging and suspend require actual hardware testing and boot logs.

Provenance: firmware input Actions run 49415919841; Samsung FUS via Asgard
4.2.3. SHA256SUMS records each output image. The trustlet manifest is generated
from that checksummed R890 donor; it is not an independent signature check.

## Verified build result

GitHub Actions run 49419061704 completed successfully for build commit
9a243734. Exact R890 IYI1 AP download, R890 JZG3 trustlet extraction, full Clang
kernel/module build, image assembly, static validation and artifact upload
all passed. Artifact: r890-oneui6-experimental (ID 16823098859, 2727809590 bytes).
The later documentation commit records the JZG3 PIT verification separately.

The output contains boot.img, dtbo.img, vbmeta.img, vbmeta_system.img,
super.img, metadata.img and userdata.img, with SHA256SUMS and kernel/trustlet
provenance. No on-watch boot or hardware test has been performed. No images
were flashed by this workflow or this task.
