# R890 full firmware build status

The GitHub firmware input run 49415919841 succeeded for both the R870 IYI1 AP
and R890 JZG3 super image. The full firmware workflow now consumes those
checksummed artifacts. Inputs are retained for three days; regenerate them
with fetch-oneui6-inputs.yml and update the run-id after expiration.

The actual firmware builder is NoszonyLab/gw4-oneui6-downgrade, pinned at
02a81dae857c545ea920e3dc48d7d3f06ccccbc9. BUILDING.md and LESSONS.md were read.
.ci/prepare-r890-builder.py applies explicit adaptations and fails if the
pinned script's expected text changes. No unreviewed moving source branch
is used. The R890 kernel source is pinned at 67e5f8d559bf5777799e6c888b6d4b231f48bba8.

Implemented:
- MODEL=R890, r890_defconfig, original Clang toolchain and full module build.
- Built base DTB with rev2 bootloader symbols, CPU topology and cpupm fixes.
- R890 DTBO built from seven Samsung revision overlays, with continuous
  non-overlapping hardware revision ranges 0–255 in Samsung table fields.
- All seven overlays applied successfully to a rev2-patched base locally.
- R890 JZG3 /tee extraction, exact expected filenames and SHA256 manifest
  tied to the checksummed donor; upstream verification uses this manifest.
- Pinned and checksummed lpunpack resolves the missing host tool.
- Magisk v31.1 APK checksum matches the official release asset digest.
- Static output validation of modules/Magisk overlay, DTB symbols/topology,
  seven merged board overlays and output sizes. No flashing commands.
- Output includes boot, dtbo, vbmeta, vbmeta_system, super, factory metadata
  and userdata, plus kernel configuration/source pin and checksums.

Remaining hardware validation:
The userspace comes from R870XXU1IYI1, not an official R890 AP. Its hardware
services/configuration have not been validated on R890. Partition dimensions
and Magisk preinit mapping mmcblk0p33 remain inherited assumptions until
checked on the watch. Passing CI is not evidence all hardware works.
Boot logs and tests of display/touch/bezel, sensors, Wi-Fi/Bluetooth, audio,
charging and suspend are required. See FIRMWARE-STATUS.md in the output.
