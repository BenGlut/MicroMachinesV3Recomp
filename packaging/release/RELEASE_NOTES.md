Micro Machines V3 as a native program for Windows, Linux and macOS (Apple Silicon), built on your computer from **your own** disc (CUE/BIN): the European one (SLES-00016) or the American one (SLUS-00559). No game code and no disc in the download.

**[How to install and play](https://github.com/BenGlut/MicroMachinesV3Recomp#play-in-four-steps)** · [All the mods](https://github.com/BenGlut/MicroMachinesV3Recomp#the-mods) · [Something does not work?](https://github.com/BenGlut/MicroMachinesV3Recomp#troubleshooting)

**New in 0.12.0**: the American disc

- **`Micro Machines V3 (USA)` (SLUS-00559) works**, at its 60 Hz. Open the second program, **`Micro_Machines_V3_USA`**, and choose your disc. It builds into its own folder, `build-usa`, and leaves a European game in the same folder as it is.
- **It is new: the mods of this project are not available with it yet** (16:9, HD textures, High Frame Rate, 8 cars, the cup, the hidden stages, the race zoom). The picture settings of the launcher are.
- With both games in one folder, they share the memory cards in `saves`; each keeps its own saves.
- Just after you set up one game, the setup window of the second one may say that running Generate again will loop. It is a false alarm: press **Generate & rebuild**. If a program offers the other game's disc, choose yours with **Browse Disc**.
- A newer engine.

**In the versions before**: 0.11.10 accepted the other European disc, 0.11.9 repaired missing shadows on Macs, 0.11.8 gave the 29 Challenge races their full speed with HD textures at 4x and used less memory, 0.11.7 made the shadows of objects on the tables HD (OpenGL, 4x or more), 0.11.6 made the moving figures of the menus HD.

**Updating**

- Unzip the new kit over your old folder, open it and click **Generate & rebuild**: your saves, save states, settings, mods and HD pack stay.
- Prefer a new folder? Start the new game once, then copy `card1.mcd` and `card2.mcd` from the old kit's `saves` folder (or `build-release/saves`) over the new ones, and `build-release/mods/texture-packs/SLES-00016-dualpass` to the same place. Keep the old folder until you have seen your saves.
- Save states of an older version may not load: save on the memory card first.

**Tested**

- macOS (Apple Silicon): on an M1, an update over 0.11.10 by **Generate & rebuild** keeps saves, two older save states, settings and the HD pack; the American game was then set up in the same folder and both were started. Five minutes of races for each game at full speed with no gap in the sound (European: High Frame Rate and HD textures; American: 60 Hz, no mods). On an M6, 30 minutes of European races (15 races of 100 seconds measured), no gap. Memory card: on a Mac, a card holding three European saves was used by both games; the American game added its own and listed it again after a restart, and the European game still listed and loaded its old ones (their data unchanged). The American game loading its own save back after a restart was seen on an M6, with a new empty card.
- Windows and Linux: built and checked automatically, not played. The Linux kit of 0.11.8 installed on a fresh Ubuntu 24.04 and started. Reports are welcome.

[Full history](https://github.com/BenGlut/MicroMachinesV3Recomp/blob/main/CHANGELOG.md)
