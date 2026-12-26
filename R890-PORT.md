# SM-R890 experimental port

This branch is based on upstream `r870-android-bl2`. The WISEBL device-tree
sources come from Samsung's SM-R890_NA_Opensource_R890XXU1IXK1 package, which
instructs applying them to the R860XXU1IXK1 kernel. They cover revisions 0–14
in six ranges and revision 15–255 in a seventh. The R870 branch uses FRESHBL
board overlays. R890 enables the WISE sensor hub, hall sensor and AP wakeup;
its large touchscreen uses WISE firmware names rather than FRESH names.

The defconfig starts from the R870 branch configuration and adopts the four
WISE-specific sensor selections from Samsung's R890 configuration; other R870
branch configuration changes are retained. Samsung's source package targets
IXK1 and does not match the supplied R890XXS2JZG3 stock DTBO firmware version.

All seven overlays have been compiled with this repository's dtc and applied to
its s5e5515 base DTB. Neither a full kernel build nor operation on the watch has
been verified. The workflow produces a kernel Image and separate DTB/DTBO files,
not a flashable boot image or DTBO partition image. A successful build alone does
not prove bootability.

## AsteroidOS (`r890-asteroid-bl2`)

`r890-port` merged with `r870-asteroid-bl2`: the options systemd, LXC and BlueZ
need are in the R890 defconfigs too, with the binderfs, Mali, pidfd and pstore
changes. One kernel runs One UI and AsteroidOS.

The touch controller of the R890 has no touch bezel. `bezel_enable` is refused
and wheel events are dropped, since `wheel_dev` does not exist on this model.
The bezel that turns is `detent_bezel` of the sensor hub driver.

Not tested on a watch.
