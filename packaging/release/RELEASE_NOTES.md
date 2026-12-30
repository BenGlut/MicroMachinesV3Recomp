Micro Machines V3 as a native program for Windows, Linux and macOS (Apple Silicon), built on your computer from **your own** disc (CUE/BIN): the European one (SLES-00016) or the American one (SLUS-00559). No game code and no disc in the download.

**[How to install and play](https://github.com/BenGlut/MicroMachinesV3Recomp#play-in-four-steps)** · [All the mods](https://github.com/BenGlut/MicroMachinesV3Recomp#the-mods) · [Something does not work?](https://github.com/BenGlut/MicroMachinesV3Recomp#troubleshooting)

**New in 0.13.2**: on Linux, a download that failed during **Generate & rebuild** could leave a slow game without a word. The set-up no longer depends on that download. If your Linux game is slow, unzip this kit over its folder and click **Generate & rebuild** again. On Windows and macOS nothing changes in the game.

**In the versions before**: 0.13.1 stopped the sound cuts on the character selection with High Frame Rate on, 0.13.0 turned off the grain on the picture and gave the American disc its mods, 0.12.1 repaired updating and HD textures with a `.chd`, 0.12.0 added the American disc, 0.11.10 accepted the other European disc, 0.11.9 repaired missing shadows on Macs, 0.11.8 gave the 29 Challenge races their full speed with HD textures at 4x and used less memory.

**Updating**

- Unzip the new kit over your old folder, open it and click **Generate & rebuild**: your saves, save states, settings, mods and HD pack stay.
- Prefer a new folder? Start the new game once, then copy `card1.mcd` and `card2.mcd` from the old kit's `saves` folder (or `build-release/saves`) over the new ones, and `build-release/mods/texture-packs/SLES-00016-dualpass` to the same place. Keep the old folder until you have seen your saves.
- Save states of an older version may not load: save on the memory card first.

**Tested**

- **Linux, with that download cut on purpose** (Ubuntu 24.04 in a container): set up with **Generate & rebuild**, the game ran and compiled its code as it played. On the first start 65% of the code ran at full speed, against 1% before.
- **Linux, this kit**: same trial with nothing cut, same result. Speed, sound and a real graphics card were not measured there.
- **Update from 0.13.1** on a Mac mini (Apple M4), with this Mac kit unzipped over the folder: memory card files unchanged, settings and HD pack kept, a save state loaded, a race ran.
- **Windows 11**: this kit was built on a real PC from a European disc, without an error. The game was not played there.
- The character selection, the American disc and a new player on a Mac were tried with 0.13.1; the game itself is the same.

[Full history](https://github.com/BenGlut/MicroMachinesV3Recomp/blob/main/CHANGELOG.md)
