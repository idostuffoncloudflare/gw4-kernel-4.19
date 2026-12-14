# R890 full firmware build status

The GitHub firmware input run 49415919841 succeeded for the initial R870 IYI1 AP
and R890 JZG3 super image. The full workflow consumes the checksummed JZG3
artifact and downloads the exact R890XXU1IYI1 AP with pinned Asgard 4.2.3.
The R870 AP is no longer used. Inputs are retained for three days; regenerate them
with fetch-oneui6-inputs.yml and update the run-id after expiration.

The actual firmware builder is NoszonyLab/gw4-oneui6-downgrade, pinned at
02a81dae857c545ea920e3dc48d7d3f06ccccbc9. BUILDING.md and LESSONS.md were read.
.ci/prepare-r890-builder.py applies explicit adaptations and fails if the
pinned script's expected text changes. No unreviewed moving source branch
is used. The R890 kernel source is pinned at 67e5f8d559bf5777799e6c888b6d4b231f48bba8.

Implemented:
- MODEL=R890, r890_defconfig, original Clang toolchain and full module build.
- Built base DTB with rev2 bootloader symbols, CPU topology and cpupm fixes.
- Matching R890 IYI1 stock DTB and DTBO from its AP, with the rev2 base-DTB
  adaptations and signature removal; every stock board overlay is validated.
- All seven overlays applied successfully to a rev2-patched base locally.
- R890 JZG3 /tee extraction, exact expected filenames and SHA256 manifest
  tied to the checksummed donor; upstream verification uses this manifest.
- Pinned and checksummed lpunpack resolves the missing host tool.
- Magisk v31.1 APK checksum matches the official release asset digest.
- Static output validation of modules/Magisk overlay, DTB symbols/topology,
  all merged stock board overlays and output sizes. No flashing commands.
- Output includes boot, dtbo, vbmeta, vbmeta_system, super, factory metadata
  and userdata, plus kernel configuration/source pin and checksums.

Remaining hardware validation:
The userspace now comes from the official R890XXU1IYI1 AP rather than R870.
The older R890 userspace with the newer boot chain still needs on-watch tests. The exact R890 JZG3 PIT now confirms boot/DTBO/vbmeta/metadata/super
dimensions and CACHE identifier 33, consistent with mmcblk0p33. The derived
partition table and source hash are in R890-PARTITIONS.json. Live mapping and
userdata capacity still need on-watch confirmation. Passing CI is not evidence all hardware works.
Boot logs and tests of display/touch/bezel, sensors, Wi-Fi/Bluetooth, audio,
charging and suspend are required. See FIRMWARE-STATUS.md in the output.
