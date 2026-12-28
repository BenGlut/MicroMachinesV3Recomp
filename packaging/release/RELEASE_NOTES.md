Micro Machines V3 as a native program for Windows, Linux and macOS (Apple Silicon), built on your computer from **your own** PAL disc (SLES-00016, CUE/BIN). No game code and no disc in the download.

**[How to install and play](https://github.com/BenGlut/MicroMachinesV3Recomp#play-in-four-steps)** · [All the mods](https://github.com/BenGlut/MicroMachinesV3Recomp#the-mods) · [Something does not work?](https://github.com/BenGlut/MicroMachinesV3Recomp#troubleshooting)

**New in 0.11.9**: missing shadows repaired

- **Some shadows were missing on Macs** with the original textures and OpenGL: a few on an M1, such as the pepper mill's in a restaurant race, more on an M4 or M6. The cause was our High Frame Rate option, even when it was off.
- With High Frame Rate and HD textures, the first race after the setup keeps full speed: the setup now compiles the two race parts that the mod changes.
- A short gap in the sound during the first play on macOS is repaired.
- A new kit unzipped over an old folder asks for the rebuild instead of starting the old game.
- Your HD pack does not change: keep it (see *Updating*).

**In the versions before**: 0.11.8 gave the 29 Challenge races their full speed with HD textures at 4x and used less memory, 0.11.7 made the shadows of objects on the tables HD (OpenGL, 4x or more), 0.11.6 made the moving figures of the menus HD, 0.11.5 made the races ready from the first start.

**Updating**

- Unzip the new kit over your old folder, open it and click **Generate & rebuild**: your saves, save states, settings, mods and HD pack stay.
- Prefer a new folder? Start the new game once, then copy `card1.mcd` and `card2.mcd` from the old kit's `saves` folder (or `build-release/saves`) over the new ones, and `build-release/mods/texture-packs/SLES-00016-dualpass` to the same place. Keep the old folder until you have seen your saves.
- Save states of an older version may not load: save on the memory card first.

**Tested**

- macOS: the repaired shadows in the game on an Apple M1 and M6, and from a recording of the drawing on an M1, M4 and M6. An update over 0.11.8 that keeps saves, save states, settings and the HD pack on an M1. With High Frame Rate and HD textures on an M4: the first two races after a fresh setup, and 22 races of one minute, at full speed with no gap in the sound; 0.11.8 and 0.11.9 ran the two heaviest ones at the same speed. On an M1 busy with other programs, those two ran at 48 steps a second instead of 50 with 3 short gaps a minute; they were not measured on a quiet M1. The speed of every Challenge race was measured with 0.11.8, not again.
- Windows and Linux: built and checked automatically, not played. The Linux kit of 0.11.8 installed on a fresh Ubuntu 24.04 and started. Reports are welcome.

[Full history](https://github.com/BenGlut/MicroMachinesV3Recomp/blob/main/CHANGELOG.md)
