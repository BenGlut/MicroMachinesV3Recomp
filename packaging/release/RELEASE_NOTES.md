Micro Machines V3 as a native program for Windows, Linux and macOS (Apple Silicon), built on your computer from **your own** disc (CUE/BIN): the European one (SLES-00016) or the American one (SLUS-00559). No game code and no disc in the download.

**[How to install and play](https://github.com/BenGlut/MicroMachinesV3Recomp#play-in-four-steps)** · [All the mods](https://github.com/BenGlut/MicroMachinesV3Recomp#the-mods) · [Something does not work?](https://github.com/BenGlut/MicroMachinesV3Recomp#troubleshooting)

**New in 0.13.1**: the sound no longer cuts on the character selection when High Frame Rate is on. High Frame Rate now pauses on that one screen; races keep it. Nothing else changes.

**In the versions before**: 0.13.0 turned off the grain on the picture and gave the American disc its mods, 0.12.1 repaired updating and HD textures with a `.chd`, 0.12.0 added the American disc, 0.11.10 accepted the other European disc, 0.11.9 repaired missing shadows on Macs, 0.11.8 gave the 29 Challenge races their full speed with HD textures at 4x and used less memory.

**Updating**

- Unzip the new kit over your old folder, open it and click **Generate & rebuild**: your saves, save states, settings, mods and HD pack stay.
- Prefer a new folder? Start the new game once, then copy `card1.mcd` and `card2.mcd` from the old kit's `saves` folder (or `build-release/saves`) over the new ones, and `build-release/mods/texture-packs/SLES-00016-dualpass` to the same place. Keep the old folder until you have seen your saves.
- Save states of an older version may not load: save on the memory card first.

**Tested**

- **Character selection**, HD textures and High Frame Rate on, on a MacBook Pro (Apple M1): full speed and no sound gap in 4 runs of 4, where 0.13.0 ran at about 75% of its speed with 30 to 38 gaps in 40 seconds. Same result on a Mac mini (Apple M4).
- **A race** with the same settings: 93 to 99 pictures a second on the M1, 99 on the M4, as before.
- **Update from 0.13.0** on the M4, with this Mac kit unzipped over the folder: memory card files unchanged, settings and HD pack kept, a save state loaded, a race ran.
- **A new player** on the M1, with the kit's own buttons: set up from a European `.cue`, a race ran, and the game started again.
- **The American disc** added in the same folder on the M1: set up, a race ran. Going from one game to the other, choose its disc again with **Browse Disc**, as before.
- **Linux** (Ubuntu 24.04 in a container): a trial kit with the same files for the game was set up with **Generate & rebuild**, the game started. Part of its code stayed slow there; the same engine is in 0.13.0, and we are looking for the cause.

Nothing of 0.13.1 was tried with a disc on Windows.

[Full history](https://github.com/BenGlut/MicroMachinesV3Recomp/blob/main/CHANGELOG.md)
