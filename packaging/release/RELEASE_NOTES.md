Micro Machines V3 Recompiled: a self-compile kit for Linux x64, Windows x64 and macOS (Apple Silicon).

**No game code, no disc.** On first start, choose your own Micro Machines V3 PAL disc (SLES-00016, CUE/BIN). The kit generates the game C from it and builds the game on your machine, then later starts go straight to the game.

- macOS (Apple Silicon) is tested. The Windows and Linux kits are built and checked by CI but not tested with this game yet: reports are welcome.
- Widescreen 16:9 is in the launcher's Mods page (off by default).
- Overlays (front end and races) are compiled in the background the first time they run, then cached: the very first menus and race of a new install may run a little slower.

See the README for what you need and the build tools the kit uses.

**Changes in 0.1.1:** the kits no longer carry an unused copy of the recompiler (psxrecomp/overlay_toolchain/psxrecomp-game.exe and psxrecomp-bios.exe) that could not start without its DLLs. Nothing else changes.
