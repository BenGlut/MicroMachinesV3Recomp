Micro Machines V3 as a native program for Windows, Linux and macOS (Apple Silicon), built on your computer from **your own** disc (CUE/BIN): the European one (SLES-00016) or the American one (SLUS-00559). No game code and no disc in the download.

**[How to install and play](https://github.com/BenGlut/MicroMachinesV3Recomp#play-in-four-steps)** · [All the mods](https://github.com/BenGlut/MicroMachinesV3Recomp#the-mods) · [Something does not work?](https://github.com/BenGlut/MicroMachinesV3Recomp#troubleshooting)

**New in 0.14.0**: smoother menus and sharper menus, both by levraigreg.

- **High Frame Rate** now covers the language selector and the Player Share, Keepsies and Prize Car screens. On a computer that cannot keep up, the extra pictures are skipped instead of slowing the game, and more sound is kept in reserve.
- **HD Textures:** pictures the menus put together, such as the letters on the Time Trial stopwatch, are now in HD.
- **Windows:** the setup builds in a folder whose path has up to 128 characters, and says so at once when it is longer.
- A newer engine.

**In the versions before**: 0.13.0 removed the grain of the picture and gave the American game its mods, 0.12.1 repaired updating and HD textures with a `.chd`, 0.12.0 added the American disc, 0.11.10 accepted the other European disc, 0.11.9 repaired missing shadows on Macs.

**Updating**

- Unzip the new kit over your old folder, open it and click **Generate & rebuild**: your saves, save states, settings, mods and HD pack stay.
- Prefer a new folder? Start the new game once, then copy `card1.mcd` and `card2.mcd` from the old kit's `saves` folder (or `build-release/saves`) over the new ones, and `build-release/mods/texture-packs/SLES-00016-dualpass` to the same place. Keep the old folder until you have seen your saves.
- Save states of an older version may not load: save on the memory card first.

**Tested**

Before the kit, on the same sources built over 0.13.0:

- **Mac mini (Apple M4):** language selector, World Map, character selection and a race with HD textures, High Frame Rate off and on: full speed, no sound gap. With the mods off, the 18 pictures of a replay are the same as with 0.13.0. The American game was set up and reached the character selection.
- **Windows 11, Intel HD Graphics 530**, a PC too slow for full speed in either version: the World Map and the Time Trial stopwatch ran; with High Frame Rate and the original textures the game went from 26 to 29 steps a second.

Not tried: the Player Share, Keepsies and Prize Car screens, and nothing on Linux.

[Full history](https://github.com/BenGlut/MicroMachinesV3Recomp/blob/main/CHANGELOG.md)
