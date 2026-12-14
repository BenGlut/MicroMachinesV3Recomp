Micro Machines V3 Recompiled: a self-compile kit for Linux x64, Windows x64 and macOS (Apple Silicon).

**No game code, no disc.** On first start, choose your own Micro Machines V3 PAL disc (SLES-00016, CUE/BIN). The kit generates the game C from it and builds the game on your machine, then later starts go straight to the game.

- macOS (Apple Silicon) is tested. The Windows and Linux kits are built and checked by CI but not tested with this game yet: reports are welcome.
- Widescreen 16:9 is in the launcher's Mods page (off by default).
- More cars in Challenge is in the launcher's Mods page too (off by default): single-player Challenge races with 6, 7 or 8 cars instead of 5, each opponent a different character.
- Race zoom is in the Mods page too (off by default): Close, Normal or Far camera in races, and Select switches between them during a race.
- Overlays (front end and races) are compiled in the background the first time they run, then cached: the very first menus and race of a new install may run a little slower.

See the README for what you need and the build tools the kit uses.

**Changes in 0.3.0:**

- New mod **Race zoom** (`mmv3.zoom`, Visual, experimental): three camera distances in races, Close, Normal (the original) and Far. Choose the one a race starts with in the Mods page (Far by default); during a race, Select switches to the next one with a short transition. With the far camera the game's culling window grows with the picture, so the scenery at the edges is still drawn, in 4:3 and in widescreen. Menus, the pre-race screen and the results keep the original view. Tested in all five languages. Netplay matches keep the original camera.

**Changes in 0.2.0:**

- New mod **More cars in Challenge** (`mmv3.challenge`, Gameplay, experimental): a single-player Challenge race starts with up to 8 cars, you and up to 7 computer opponents. The game normally races 5. The four original opponents stay; the extra ones are the characters not already in the race, so all eight are different. The race, the results (1st to 8th), lives and game over work as usual, in all five languages. Choose 5 (original), 6, 7 or 8 cars.
- README: a step-by-step guide to install and play.

**Changes in 0.1.1:** the kits no longer carry an unused copy of the recompiler (psxrecomp/overlay_toolchain/psxrecomp-game.exe and psxrecomp-bios.exe) that could not start without its DLLs.
