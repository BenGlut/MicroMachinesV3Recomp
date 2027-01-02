Micro Machines V3 as a native program for Windows, Linux and macOS (Apple Silicon), built on your computer from **your own** disc (CUE/BIN): the European one (SLES-00016) or the American one (SLUS-00559). No game code and no disc in the download.

**[How to install and play](https://github.com/BenGlut/MicroMachinesV3Recomp#play-in-four-steps)** · [All the mods](https://github.com/BenGlut/MicroMachinesV3Recomp#the-mods) · [Something does not work?](https://github.com/BenGlut/MicroMachinesV3Recomp#troubleshooting)

**0.16.0 candidate — PGXP precision, validation in progress.**

The European configuration removes the half-pixel PGXP precision clamp and disables screen-position fallback. The existing PGXP option stays optional. The base runtime, engine, High Frame Rate source and HD generator are unchanged, preserving the existing save-state ABI. The experimental full-hook runtime is not included because it refused older instant saves. M4/M1, visual, update and exact-kit checks remain in progress; this candidate is not a validated release.

**Previous 0.15.1 — clean setup payloads.**

The setup kits exclude memory-card and save-state files, including captured memory-card fixtures. Every other file, including test sources and CMake declarations, is verified unchanged. Game code, the HD generator, pack version and High Frame Rate behavior are unchanged from 0.15.0. New exact-kit checks on M4 measure 99.500 / 99.479 pictures/s in two cold 45-second PAL HD4x races, with no picture interval over 50 ms or measured audio underrun. All 80 full-window map captures retain the four blue panels. Updating an authentic 0.15.0 installation preserves the tested native SPIDER card, settings and mod state. Linux builds and reaches the language screen; Windows reaches a moving race. Game volume was zero on the measured Mac runs; acoustic quality was not checked. [0.15.1 payload checks, measurements and limits](https://github.com/BenGlut/MicroMachinesV3Recomp/blob/main/docs/validation/2027-01-02-setup-payload-0151.md). The 0.15.0 figures below remain historical results.

**0.15.0 — sharper pre-race portraits and more menu pictures.**

- Recognize whole portrait textures assembled from consecutive row uploads.
- Preserve the original small letters, with transparent corners on their enlarged outlines.
- Cover 86 more European source visuals from PRESENT.DAT and RESULTS.DAT. The 7,400-PNG pack covers 3,928 of 3,928 entries in the checked inventory; 3,904 have their own two-pass picture. This does not mean every screen is entirely in HD.
- On the identical menu route, applied HD draws increase from 1,085,660 to 1,102,979 out of 1,138,372. Two clean-source M1 races retain 99.510 / 99.511 pictures/s with no measured audio underrun; game volume was zero, so this is not a listening test.
- High Frame Rate behavior stays as in 0.14.0, including the precautionary character-selection pause. No 16x pack or complete multi-mode route was tested.

[0.15.0 measurements and limits](https://github.com/BenGlut/MicroMachinesV3Recomp/blob/main/docs/validation/2027-01-02-menu-hd.md). Fresh-kit M4 races measure 99.504 / 99.504 pictures/s, with zero measured audio underruns. Two 40-image map sequences retain the blue panels without black blocks. Updating a copied public 0.14.0 installation preserves the tested memory card, settings and mod state, and reloads the same native SPIDER profile. Windows reaches a moving race; Linux builds and starts. Volume was zero on the measured Mac runs; audible quality was not checked.

**Previous 0.14.0 description and measurements (unchanged)**

**0.14.0 — smoother PAL races and a repaired World Map.**

**High Frame Rate v2 — by [Gregware-p](https://github.com/Gregware-p)**

HFR v2 introduces adaptive frame interpolation to improve compatibility with demanding HD texture packs, including **16× textures**.

The rendering engine now dynamically adjusts the number of interpolated frames according to available CPU and GPU resources, prioritizing **uninterrupted audio playback and native frame delivery**. When the system cannot sustain the requested frame rate, interpolation is automatically reduced to preserve the original gameplay speed and audio continuity.

Additional improvements include:

- Optimized HD texture uploads to reduce rendering stalls.
- Improved frame pacing and resource management.
- Extended interpolation support for four additional screens: Language Selection, Player Share, Keepsies and Prize Car.

All existing HFR settings remain unchanged.

High Frame Rate still pauses on the character selection to protect the sound.

- **The World Map:** two sets of 40 consecutive pictures on each Mac keep the four blue panels and show no new black blocks.

**In the versions before**: 0.13.0 removed the grain of the picture and gave the American game its mods, 0.12.1 repaired updating and HD textures with a `.chd`, 0.12.0 added the American disc, 0.11.10 accepted the other European disc, 0.11.9 repaired missing shadows on Macs.

**Updating**

- Unzip the new kit over your old folder, open it and click **Generate & rebuild**: your saves, save states, settings, mods and HD pack stay.
- Prefer a new folder? Start the new game once, then copy `card1.mcd` and `card2.mcd` from the old kit's `saves` folder (or `build-release/saves`) over the new ones, and `build-release/mods/texture-packs/SLES-00016-dualpass` to the same place. Keep the old folder until you have seen your saves.
- Save states of an older version may not load: save on the memory card first.
- Checked from public 0.13.2: the entire memory card and settings stayed byte-identical across the update and rebuild; the same genuine saved profile loaded again.

**Measured separately for this release**

PAL races were checked with HD textures at 4x. No 16x texture pack was tested.

- **MacBook Pro M1, 16 GB:** 99.503 / 99.529 pictures/s; the same-machine 0.13.0 comparison gives 99.518 / 99.515.
- **Apple M4:** 99.492 / 99.477 pictures/s, from fresh kit runs and reviewed start/end pictures.
- Audio software counters show no underruns; game volume was zero, so this is not a listening test.
- The 1 January Linux first-day check reached frame 6239 and compiled five code files. This proves installation, build and launch, not speed or sound.
- **Windows 11:** the fresh trial kit generated in 367 seconds and built in 77 seconds. Language, map, character, name and driver portraits were checked, then the game was closed. Moving cars, speed, sound, HD pack and old saves were not tested on Windows.
- Player Share, Keepsies and Prize Car were not newly tested here.

[Detailed measurements and limits](https://github.com/BenGlut/MicroMachinesV3Recomp/blob/main/docs/validation/2027-01-01-m1-pr4.md).

[Full history](https://github.com/BenGlut/MicroMachinesV3Recomp/blob/main/CHANGELOG.md)
