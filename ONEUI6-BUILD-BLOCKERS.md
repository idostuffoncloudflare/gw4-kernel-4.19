# One UI 6 R890 firmware build: preflight findings

No full firmware build has been dispatched. The workflow is a disabled draft, not a complete
R890 firmware port. Its build job has `if: ${{ false }}`. Do not simply remove
that guard: the remaining model integration below must first be implemented.

## Actual build system

The kernel repository has no build.sh, docs/BUILDING.md or docs/LESSONS.md.
These are in NoszonyLab/gw4-oneui6-downgrade, inspected at commit
02a81dae857c545ea920e3dc48d7d3f06ccccbc9. Both documents were read in full.
The draft checks out that repository at this commit separately.

The project assembles a firmware derivative from proprietary stock images;
it does not compile the complete Android userspace from source.

## Inputs

* R870XXU1IYI1 AP archive: SamFw lists it, but direct HTTP access here returned
  403. No firmware bytes were downloaded. A downloadable archive or direct
  download URL is required, followed by SHA256 validation and extraction.
* R890XXS2JZG3 firmware: SamFw lists it, but direct HTTP access returned 403.
  Only boot, recovery, dtbo and BL are currently saved in the known output
  folder; no super.img was found there or in the known build root. Need full
  AP download, extract super.img.lz4, decompress, and convert sparse to raw
  where necessary. The draft currently takes the extracted super.img URL.
* Magisk v31.1 is already available locally at
  /data/local/nhsystem/kali-arm64/root/gw4-r890-build/Magisk-v31.1.apk.
  Its utility script reports version 31.1, code 31100. The CI draft downloads
  the same release from upstream; pin/verify its official APK checksum.

## R890 integration required

1. MODEL=R870 selects exynos5515-freshbl_defconfig and kernel/source.txt's
   NoszonyLab R870 source pin 64259d4812dc6eb88abeb9cfc59f872a52eb635d.
   It never consumes this fork's R890 changes. Add a deliberate fork source
   pin and R890 defconfig selection, retaining the full module build.
2. cmd_images patches the base DTB from the R870 AP; it does not select our
   R890 DTB or compile R890 DTBO tables. It copies stock R870 dtbo.img. Review
   and implement R890 board revision mapping, overlays, and rev2 bootloader
   DTB patches before labelling any image for R890. R870 userspace/hardware
   configuration also needs review; sharing a SoC/panel size is not proof.
3. MODEL=R870 validates trustlets against overlay/trustlets-R870XXS2JZG3.sha256.
   R890 JZG3 trustlets need their own authenticated extraction, reference
   manifest and explicit model-independent checksum-file override. Do not
   skip validation or pretend R870 hashes authenticate an R890 donor.
4. PREINITDEVICE defaults to mmcblk0p33. Verify the R890 partition mapping
   and partition sizes rather than assuming R870's values apply.

## CI and image requirements

Ubuntu 22.04 host needs Podman plus curl, git, tar, unzip, lz4, simg2img,
Python, debugfs and lpunpack. The draft installs the known Jammy sparse
utilities but still needs a pinned lpunpack source/build provision. Podman
builds a Debian bookworm container with the original clang 11 toolchain;
the earlier GCC-only kernel workflow is not this pipeline.

Allow disk space for two firmware downloads, decompressed partitions,
source/toolchains/container layers and output copies. Check runner capacity
before scheduling; several copies of a 5 GiB super image are involved.
Artifact storage and retention must cover the large image set.

super.img is emitted in work/fw/, not work/images/. metadata.img and
userdata.img are also part of the documented fresh One UI 6 setup, so the
draft stages these alongside the five requested image names. This is not
an instruction to flash them or preserve current user data.

LESSONS.md explains signature footer removal, rev2 bootloader DTB symbols,
gzip kernel, ACPM/display/cpupm fixes, new trustlets and rebuilt kernel
modules. The custom 4.19 kernel is intended for the full older userspace
with those adaptations, not as a drop-in JZG3 Android 16 kernel.

No watch partitions have been written by this task. The existing GCC build
workflow is unchanged; the full-build draft has no push trigger. The separate input-fetch workflow has its own branch-limited push trigger.

## Samsung FUS alternative and GitHub input job

The existing Asgard 4.2.3 installation accepts both exact firmware versions.
Local downloads were started under /root/gw4-r890-build/oneui6-inputs; partial
files are not validated firmware inputs. SamFw access is no longer required.

fetch-oneui6-inputs.yml downloads the R870 AP archive and R890 super image
in separate Ubuntu 22.04 GitHub jobs using asgard-fus==4.2.3. It validates AP
members / super magic and writes SHA256SUMS before artifact upload. These
hashes record the downloaded bytes; they are not an independent Samsung
signature attestation. Python dependency versions are recorded alongside.
This job does not build firmware. Its artifacts expire after three days.
The full firmware job stays disabled until R890 integration is complete.
