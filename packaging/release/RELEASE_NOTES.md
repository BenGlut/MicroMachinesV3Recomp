Micro Machines V3 as a native program for Windows, Linux and macOS (Apple Silicon), built on your computer from **your own** disc (CUE/BIN): the European one (SLES-00016) or the American one (SLUS-00559). No game code and no disc in the download.

**[How to install and play](https://github.com/BenGlut/MicroMachinesV3Recomp#play-in-four-steps)** · [All the mods](https://github.com/BenGlut/MicroMachinesV3Recomp#the-mods) · [Something does not work?](https://github.com/BenGlut/MicroMachinesV3Recomp#troubleshooting)

**Prepared for 0.14.0 — publication pending the remaining checks.**

- **High Frame Rate, repaired by levraigreg:** PAL races with HD textures at 4x keep about 99.5 pictures a second on Apple M1 and M4. Each Mac completed two 45-second checks with no picture interval over 50 ms and no measured audio underrun.
- **The World Map:** two sets of 40 consecutive pictures on each Mac keep the four blue panels and show no new black blocks.

**In the versions before**: 0.13.0 removed the grain of the picture and gave the American game its mods, 0.12.1 repaired updating and HD textures with a `.chd`, 0.12.0 added the American disc, 0.11.10 accepted the other European disc, 0.11.9 repaired missing shadows on Macs.

**Updating**

- Unzip the new kit over your old folder, open it and click **Generate & rebuild**: your saves, save states, settings, mods and HD pack stay.
- Prefer a new folder? Start the new game once, then copy `card1.mcd` and `card2.mcd` from the old kit's `saves` folder (or `build-release/saves`) over the new ones, and `build-release/mods/texture-packs/SLES-00016-dualpass` to the same place. Keep the old folder until you have seen your saves.
- Save states of an older version may not load: save on the memory card first.

**Measured for this preparation**

- **MacBook Pro M1, 16 GB:** 99.509 / 99.529 pictures/s; the same-machine 0.13.0 comparison gives 99.518 / 99.515.
- **Apple M4:** 99.468 / 99.505 pictures/s, from the existing test receipts and reviewed start/end pictures.
- Audio software counters show no underruns; game volume was zero, so this is not a listening test.
- The 1 January Linux first-day check reached frame 6348 and compiled five code files. This proves installation, build and launch, not speed or sound.
- **Windows 11:** the existing trial kit generated in 377 seconds and built in 153 seconds. Logo, language, map, character and driver screens were checked; a race loaded on its starting grid, then closed normally. Moving cars, speed, sound, HD pack and old saves were not tested on Windows.
- Player Share, Keepsies and Prize Car were not newly tested here.

[Detailed measurements and limits](https://github.com/BenGlut/MicroMachinesV3Recomp/blob/wip/nuit-014-test/docs/validation/2027-01-01-m1-pr4.md).

[Full history](https://github.com/BenGlut/MicroMachinesV3Recomp/blob/main/CHANGELOG.md)
