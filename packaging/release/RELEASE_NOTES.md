Micro Machines V3 as a native program for Windows, Linux and macOS (Apple Silicon), built on your computer from **your own** PAL disc (SLES-00016, CUE/BIN). No game code and no disc in the download.

**[How to install and play](https://github.com/BenGlut/MicroMachinesV3Recomp#play-in-four-steps)** · [All the mods](https://github.com/BenGlut/MicroMachinesV3Recomp#the-mods) · [Something does not work?](https://github.com/BenGlut/MicroMachinesV3Recomp#troubleshooting)

**New in 0.11.7**: HD shadows

- **The shadows of objects on the tables are now HD**, with their true outline instead of saw-tooth edges.
- They come with *HD Textures (from your disc)*, at an internal resolution of 4x or more, with the OpenGL renderer. With another renderer, the original shadows stay.
- After a restart, a save state made in the middle of a race shows the original shadows until the next race.
- Your HD pack does not change: keep it (see *Updating*).
- Still original: the films (intro and moving portraits).

**Replays are no longer recorded unless you turn them on**: *Playable Replays* in Mods is now off by default. A choice you already made is kept. You can delete the files in `saves/replays` if you do not want them.

**In the versions before**: 0.11.6 made the moving figures of the menus HD, 0.11.5 made the races ready from the first start, 0.11.4 made the menus HD and tries another graphics card when one fails.

**Updating**

- Memory cards: copy `card1.mcd` and `card2.mcd` from the old kit's `saves` folder (or `build-release/saves`) over the new ones, after you have started the new game once. Keep the old folder until you have seen your saves.
- HD pack: copy `build-release/mods/texture-packs/SLES-00016-dualpass` to the same place in the new kit. Without it, the pack is made again in a few minutes.
- Save states of an older version may not load: save on the memory card first.

**Tested**

- macOS: played by scripts on an Apple M1, at full speed in the restaurant, seven races in English and one in each other language. An HD session over many tracks used up to 1.3 GB of memory.
- Windows and Linux: built and checked automatically, not played yet. Reports are welcome.

[Full history](https://github.com/BenGlut/MicroMachinesV3Recomp/blob/main/CHANGELOG.md)
