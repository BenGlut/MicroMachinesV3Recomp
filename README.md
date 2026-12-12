# Micro Machines V3 Recomp

A native port of **Micro Machines V3** (PlayStation, PAL, SLES-00016), built by static recompilation with
[psxrecomp](https://github.com/RetroPortingToolKit/psxrecomp) and
[recomp-ui](https://github.com/RetroPortingToolKit/recomp-ui).

**No game data is included.** You need your own disc image of the PAL release. The launcher checks it, then generates and compiles the game on your machine.

| | |
|---|---|
| Game | Micro Machines V3 (Codemasters, 1997) |
| Disc | Europe, SLES-00016, `Micro Machines V3 (Europe) (En,Fr,De,Es,It) (EDC)` |
| Status | Development project, no release builds yet |
| Tested on | macOS (Apple Silicon) |

## What works

- **The game** boots and plays, from the intro and front end to races.
- **Races** are compiled ahead of time in all five languages. The English demo race runs at full speed (50 Hz) with no code left on the interpreter.
- **The German front end** is also compiled ahead of time.
- **The English, French, Italian and Spanish front ends** still run on the interpreter. psxrecomp cannot compile them ahead of time yet, see [psxrecomp#1130](https://github.com/RetroPortingToolKit/psxrecomp/issues/1130).
- **Widescreen** comes as an optional mod (`mmv3.widescreen`), with the floor and edge culling widened for the race view.
- **Netplay** goes through recomp-net. Two local peers stayed in sync in a test.
- **Idle skip** skips the race engine's VSync wait loops (`idle_skip_poll_sites` in `game.toml`).
- **Saves** go to native memory cards, with the bundled OpenBIOS.

## Framework

The `psxrecomp` submodule points to
[BenGlut/psxrecomp, branch `micro-machines-v3`](https://github.com/BenGlut/psxrecomp/tree/micro-machines-v3). It is upstream master plus these fixes, which are not merged upstream yet:

- [#1126](https://github.com/RetroPortingToolKit/psxrecomp/pull/1126): size PS-X EXE images by `t_size`. Needed to compile this game's overlays ahead of time.
- [#1115](https://github.com/RetroPortingToolKit/psxrecomp/pull/1115): keep a branch and its delay slot together at the text floor split.
- [#1070](https://github.com/RetroPortingToolKit/psxrecomp/pull/1070): CD-ROM command latency.
- [#1071](https://github.com/RetroPortingToolKit/psxrecomp/pull/1071): read seek time.
- The OpenBIOS re-pin for the save files fix, VSync poll idle skip, widescreen side shutters, and `sxy_read_sites` widescreen culling.

The submodule will move back to upstream once these are merged.

## Build

You need CMake, Ninja, a C/C++ compiler and Python 3.11 or newer. The first-time setup is described in [psxrecomp's GETTING_STARTED](https://github.com/RetroPortingToolKit/psxrecomp/blob/master/docs/GETTING_STARTED.md).

```bash
git clone --recursive https://github.com/BenGlut/MicroMachinesV3Recomp.git
cd MicroMachinesV3Recomp
python3 psxrecomp/psxrecomp_cli.py generate --config game.toml --project-root . \
  --disc "/path/to/Micro Machines V3 (Europe) (En,Fr,De,Es,It) (EDC).cue"
python3 psxrecomp/psxrecomp_cli.py rebuild --config game.toml --project-root . \
  --build-dir build-release --no-pgo
```

`generate` checks the disc, writes the game C to `generated/`, then compiles the overlays listed in `aot/overlays.json` ahead of time. Expect from several minutes to a couple of hours on the first run, depending on the machine. On a 16 GB machine, keep `PSXRECOMP_AOT_WORKERS` low (2 to 4).

## Legal

You must own the original game. Disc images, BIOS dumps, saves, `generated/` (the recompiled game C) and `.cache/` (which holds bytes read from the disc) are ignored by git and must never be committed. The runtime uses the bundled MIT OpenBIOS.

Micro Machines is a trademark of its owners. This project is not affiliated with Codemasters.

## Symbols

Progressive map: `symbols.toml`, then `python3 tools/sync_symbols.py`, then `psx_symbols.h` (`PSX_FN_*`). See `psxrecomp/docs/SYMBOLS.md`.

<!-- retcomm-readme-raid -->
---

<p align="center">
  <sub><b>R.A.I.D. — Retro AI Development</b> · a Discord for AI-assisted retro reverse-engineering, decomp &amp; recomp</sub>
</p>

<p align="center">
  <a href="https://discord.gg/Ad9BwSzctP"><img src=".github/raid-discord.png" alt="Join the Retro AI Development (R.A.I.D.) Discord" width="200"></a>
</p>
<!-- /retcomm-readme-raid -->
