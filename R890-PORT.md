# SM-R890 experimental port

This branch is based on upstream `r870-android-bl2`. Its configuration copies the
R870 configuration. The two WISEBL overlays were extracted from the SM-R890
R890XXS2JZG3 stock DTBO image and cover revisions 0–14 and 15–32. The stock
base DTB and this branch both identify an s5e5515 SoC; the R870 branch otherwise
uses FRESHBL overlays. Among the stock R890 overlay differences are model number
890 and a switch from Broadcom to Infineon WLAN at revision 15.

The stock overlay targets `abox_rmem`; the 4.19 base uses `abox_dram_rmem`.
The overlay reference is adapted to the latter, which lets both overlays apply
to the compiled 4.19 base tree. All other decompiled overlay properties match
the stock images after recompiling with dtc. This adaptation and the stock
Android 16 overlay have not been validated against the 4.19 drivers or hardware.
The workflow produces a kernel Image and separate DTB/DTBO files, not a flashable
boot image or DTBO partition image. A successful build does not prove bootability.
