Micro Machines V3 as a native program for Windows, Linux and macOS (Apple Silicon), built on your computer from **your own** PAL disc (SLES-00016, CUE/BIN). No game code and no disc in the download.

**[How to install and play](https://github.com/BenGlut/MicroMachinesV3Recomp#play-in-four-steps)** · [All the mods](https://github.com/BenGlut/MicroMachinesV3Recomp#the-mods) · [Something does not work?](https://github.com/BenGlut/MicroMachinesV3Recomp#troubleshooting)

**New in 0.11.10**: the other European disc is accepted

- **`Micro Machines V3 (Europe) (En,Fr,De,Es,It)` without `(EDC)` works.** It holds the same game, and the setup refused it.
- A newer engine.
- Your HD pack does not change: keep it (see *Updating*). If you play with 0.11.9 and your disc is accepted, you gain nothing new.

**In the versions before**: 0.11.9 repaired missing shadows on Macs, 0.11.8 gave the 29 Challenge races their full speed with HD textures at 4x and used less memory, 0.11.7 made the shadows of objects on the tables HD (OpenGL, 4x or more), 0.11.6 made the moving figures of the menus HD.

**Updating**

- Unzip the new kit over your old folder, open it and click **Generate & rebuild**: your saves, save states, settings, mods and HD pack stay.
- Prefer a new folder? Start the new game once, then copy `card1.mcd` and `card2.mcd` from the old kit's `saves` folder (or `build-release/saves`) over the new ones, and `build-release/mods/texture-packs/SLES-00016-dualpass` to the same place. Keep the old folder until you have seen your saves.
- Save states of an older version may not load: save on the memory card first.

**Tested**

- macOS: set up on an M4 from the disc without `(EDC)`, races compiled during the setup, then about 40 minutes of races with High Frame Rate and HD textures (15 races of 100 seconds measured) at full speed with no gap in the sound. An update over 0.11.9 by **Generate & rebuild** on an M1 keeps saves, save states, settings and the HD pack. The speed of every Challenge race was measured with 0.11.8, not again.
- Windows and Linux: built and checked automatically, not played. The Linux kit of 0.11.8 installed on a fresh Ubuntu 24.04 and started. Reports are welcome.

[Full history](https://github.com/BenGlut/MicroMachinesV3Recomp/blob/main/CHANGELOG.md)
