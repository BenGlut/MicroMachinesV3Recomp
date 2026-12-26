Micro Machines V3 as a native program for Windows, Linux and macOS (Apple Silicon), built on your computer from **your own** PAL disc (SLES-00016, CUE/BIN). No game code and no disc in the download.

**[How to install and play](https://github.com/BenGlut/MicroMachinesV3Recomp#play-in-four-steps)** · [All the mods](https://github.com/BenGlut/MicroMachinesV3Recomp#the-mods) · [Something does not work?](https://github.com/BenGlut/MicroMachinesV3Recomp#troubleshooting)

**New in 0.11.6**: the moving figures of the menus in HD

- **277 more HD pictures**: the sumo wrestlers, the walking children, the dog, the kite, the shining cup and the other animations of the menus, in all five languages. If you already have an HD pack, keep it (see *Updating*): the new kit completes it, in about half a minute on our Mac with an M1 chip.
- **Still original**: the films (intro and moving portraits) and the shadows of objects on the tables.

**New in 0.11.5**: races at full speed from the first start

- **The setup now compiles the races**, in all five languages. Before, the game did it while you played, and the first race could slow down with gaps in the sound.
- **The setup is longer for it**: about 5 and a half minutes instead of 2 on our Mac with an M1 chip. The finished folder takes 1.7 GB instead of 1 GB.
- The first menus of a new install can still be slower: the game compiles them in the background and keeps the finished parts for the next start.

**New in 0.11.4**: HD menus, and help for graphics cards that fail

- **The menus are now HD**: 331 more pictures, for the language screen and the menus of the five languages. If you already have an HD pack, keep it (see *Updating*): the new kit completes it in about a minute.
- The moving portraits of the characters keep the original picture: they are a film, not textures.
- **If your graphics card fails while the HD pack is made, another one is tried**, for example the graphics chip of the processor. You can also choose the card yourself: **Mods** page, *Graphics card for pass 2*. A pack that stayed with the first pass is made again once. We could only test this with a program that imitates the failure, not on a real RTX 5090: please tell us what you see.

Thanks to Gregware-p, who tests the HD textures on Windows, reported the menu pictures that were missing and the failing card, and sent the test that shows it.

**New in 0.11.3**: cleaner HD edges and a newer engine

- **HD names and menu letters now have smooth edges**, without steps or dashes. If you already have an HD pack, keep it (see *Updating*): the new kit corrects it in less than a minute.
- **Save states made with 0.11.2 or earlier do not load in this version**: save on the memory card before you update. Save states made from now on record what they need, so later versions can try them; when one does not fit, the game tells you.
- **Windows: the kit can be built in a folder with accents or non-Latin letters** in its name.
- Two texture packs in one folder no longer turn all HD textures off: the automatic pack stays on.

**New in 0.11.2**: four corrections of the HD textures

- **Your own pack and the automatic one no longer hide each other.** *HD Textures (from your disc)* alone shows the pack made from your disc. With *HD Texture Packs* on as well, your pack comes first and the automatic one fills in the rest.
- **No more black dots round smoke and shadows.**
- **Pictures damaged by the graphics card are refused.** The AI of the second pass can return noise or stripes on some cards. The tool now checks every picture and keeps the first pass for a damaged one. We have no card that does this, so please tell us what you see.
- **Texture packs whose file names are plain numbers now load** from a `replacements` folder, and the game's log says when a pack has no usable picture.

Thanks to Gregware-p, who tested the HD textures on Windows and reported the first and the third. The HD method is now called **DualPass HD** (TwinPass HD before); nothing changes for you.

**New in 0.11.1**

- Fixed on Windows: making the HD pack from the launcher could stay stuck. Thanks to Gregware-p, who found and fixed it.

**New in 0.11.0**

- **HD textures with one switch.** Turn on *HD Textures (from your disc)* in the launcher's **Mods** page and choose an internal resolution of 4x or more. The launcher makes the pack from your disc: a few minutes, once. Then press Play. [See the difference](https://github.com/BenGlut/MicroMachinesV3Recomp#hd-textures).
  - The second pass downloads Real-ESRGAN once (about 50 MB). Without a connection or a suitable graphics card, you get the first pass only.
  - The colours now match the original better than with the 0.10.0 tool.
- **The whole HD pack is ready from the start**, and takes less memory. Thanks to Gregware-p.

**Updating**

- Your memory cards, `card1.mcd` and `card2.mcd`, are in the old kit's `saves` folder, or in `build-release/saves` if you changed settings in the setup window. After the setup of the new kit, start the game once and quit, then copy them over the new ones, in the folder where the new kit made them. Keep the old folder until you have seen your saves.
- The HD pack: also copy the old kit's `build-release/mods/texture-packs/SLES-00016-dualpass` (up to 0.11.1: `SLES-00016`) to the same place in the new kit. Open the launcher with *HD Textures (from your disc)* on: it corrects and completes the pack by itself. Without it, the pack is made again in a few minutes.
- Save states made with an older version do not load: save on the memory card first.

**Tested**

- macOS: played. Windows and Linux: built and checked automatically, not played yet. The HD tool is tested there the way the launcher runs it, on made-up textures; the switch itself has not been tried with a real disc. Reports are welcome.
- On our Mac with an M1 chip, the first race of a new install ran at full speed without a gap in the sound, with the kit's own settings and with the High Frame Rate mod on a restaurant track. The setup time on Windows and Linux with a real disc is not measured.

[Full history](https://github.com/BenGlut/MicroMachinesV3Recomp/blob/main/CHANGELOG.md)
