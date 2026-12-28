Micro Machines V3 as a native program for Windows, Linux and macOS (Apple Silicon), built on your computer from **your own** disc (CUE/BIN): the European one (SLES-00016) or the American one (SLUS-00559). No game code and no disc in the download.

**[How to install and play](https://github.com/BenGlut/MicroMachinesV3Recomp#play-in-four-steps)** · [All the mods](https://github.com/BenGlut/MicroMachinesV3Recomp#the-mods) · [Something does not work?](https://github.com/BenGlut/MicroMachinesV3Recomp#troubleshooting)

**New in 0.12.1**: two repairs for players whose disc image is a `.chd` (or who chose the `.bin` instead of the `.cue`). Players with the `.cue` + `.bin` have nothing new.

- **Updating works.** The second **Generate & rebuild** in a folder failed ("... needs it as a cue/bin"), so these players could not update the game. Unzip this kit over your old folder and click **Generate & rebuild**.
- **HD Textures work with a `.chd`.** Turning them on stopped the game from starting: the tool that makes the pack could not read the file.

**In the versions before**: 0.12.0 added the American disc (SLUS-00559, its own program `Micro_Machines_V3_USA`, without the mods yet), 0.11.10 accepted the other European disc, 0.11.9 repaired missing shadows on Macs, 0.11.8 gave the 29 Challenge races their full speed with HD textures at 4x and used less memory, 0.11.7 made the shadows of objects on the tables HD (OpenGL, 4x or more).

**Updating**

- Unzip the new kit over your old folder, open it and click **Generate & rebuild**: your saves, save states, settings, mods and HD pack stay.
- Prefer a new folder? Start the new game once, then copy `card1.mcd` and `card2.mcd` from the old kit's `saves` folder (or `build-release/saves`) over the new ones, and `build-release/mods/texture-packs/SLES-00016-dualpass` to the same place. Keep the old folder until you have seen your saves.
- Save states of an older version may not load: save on the memory card first.

**Tested**

- @TESTED@

[Full history](https://github.com/BenGlut/MicroMachinesV3Recomp/blob/main/CHANGELOG.md)
