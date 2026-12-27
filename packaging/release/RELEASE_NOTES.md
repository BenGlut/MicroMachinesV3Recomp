Micro Machines V3 as a native program for Windows, Linux and macOS (Apple Silicon), built on your computer from **your own** PAL disc (SLES-00016, CUE/BIN). No game code and no disc in the download.

**[How to install and play](https://github.com/BenGlut/MicroMachinesV3Recomp#play-in-four-steps)** · [All the mods](https://github.com/BenGlut/MicroMachinesV3Recomp#the-mods) · [Something does not work?](https://github.com/BenGlut/MicroMachinesV3Recomp#troubleshooting)

**New in 0.11.8**: a slow race repaired

- **Full speed in the 29 Challenge races** with HD textures at 4x, measured on an Apple M1. One Rack 'n Roll race could fall to 32 steps a second instead of 50, with gaps in the sound.
- **Less memory**: 880 MB at most in an HD session over seven tracks, 1.3 GB before.
- **Play works just after the HD pack is made.** Before, the launcher could refuse to start and had to be opened again.
- Your HD pack does not change: keep it (see *Updating*).

**In the versions before**: 0.11.7 made the shadows of objects on the tables HD (OpenGL, 4x or more) and stopped recording replays by default, 0.11.6 made the moving figures of the menus HD, 0.11.5 made the races ready from the first start, 0.11.4 made the menus HD and tries another graphics card when one fails.

**Updating**

- **Unzip into a new folder. Over the old one, the old game would still start.**
- Memory cards: copy `card1.mcd` and `card2.mcd` from the old kit's `saves` folder (or `build-release/saves`) over the new ones, after you have started the new game once. Keep the old folder until you have seen your saves.
- HD pack: copy `build-release/mods/texture-packs/SLES-00016-dualpass` to the same place in the new kit. Without it, the pack is made again in a few minutes.
- Save states of an older version may not load: save on the memory card first.

**Tested**

- macOS: played by scripts on an Apple M1: every Challenge race, the HD pack made and played at once, and an update that keeps the HD pack of 0.11.7 and a memory card of 0.11.2.
- Windows and Linux: built and checked automatically, not played yet. Reports are welcome.

[Full history](https://github.com/BenGlut/MicroMachinesV3Recomp/blob/main/CHANGELOG.md)
