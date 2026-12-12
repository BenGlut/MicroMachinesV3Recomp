# Micro Machines V3 Recompiled

[![Framework: psxrecomp](https://img.shields.io/badge/framework-psxrecomp-2f6fd6)](https://github.com/RetroPortingToolKit/psxrecomp)
[![Disc: SLES-00016 (PAL)](https://img.shields.io/badge/disc-SLES--00016%20PAL-555)](#what-you-need)
[![Tested on macOS (Apple Silicon)](https://img.shields.io/badge/tested-macOS%20Apple%20Silicon-555)](#macos)
[![GitHub release](https://img.shields.io/github/v/release/BenGlut/MicroMachinesV3Recomp)](https://github.com/BenGlut/MicroMachinesV3Recomp/releases/latest)
[![GitHub downloads](https://img.shields.io/github/downloads/BenGlut/MicroMachinesV3Recomp/total)](https://github.com/BenGlut/MicroMachinesV3Recomp/releases)

A native port of **Micro Machines V3** (PlayStation, 1997), built by static recompilation of
your own disc. The game runs as native code, not under an emulator, at high resolution and in
16:9 widescreen.

<p align="center">
  <img src="docs/screenshots/race-billiards.jpg" alt="Racing along the edge of a billiard table in 16:9 at 1080p" width="860">
</p>

| | |
|---|---|
| Game | Micro Machines V3, Codemasters, 1997 |
| Disc | Europe (PAL), SLES-00016, `Micro Machines V3 (Europe) (En,Fr,De,Es,It) (EDC)` |
| Languages | English, French, German, Italian, Spanish |
| Release kits | Windows x64, Linux x64, macOS (Apple Silicon); macOS tested |
| Framework | [psxrecomp](https://github.com/RetroPortingToolKit/psxrecomp) and [recomp-ui](https://github.com/RetroPortingToolKit/recomp-ui), pinned to [BenGlut/psxrecomp `micro-machines-v3`](https://github.com/BenGlut/psxrecomp/tree/micro-machines-v3) until its open pull requests are merged ([details](#framework)) |

> You must own the original game. This repository contains no game code or data: the game is
> generated from your own disc, on your own machine. See [Legal](#legal).

## Contents

- [Screenshots](#screenshots)
- [Features](#features)
- [Status](#status)
- [Playing](#playing)
- [Building from source](#building-from-source)
- [Framework](#framework)
- [Repository layout](#repository-layout)
- [Credits](#credits)
- [Legal](#legal)

## Screenshots

| | |
|:---:|:---:|
| <img src="docs/screenshots/race-desk.jpg" alt="A race across an office desk"> | <img src="docs/screenshots/race-dinner.jpg" alt="A race between peas and carrots on a dinner table"> |
| <img src="docs/screenshots/race-pond.jpg" alt="Boats racing on a garden pond"> | <img src="docs/screenshots/race-felt.jpg" alt="A race on green felt"> |
| <img src="docs/screenshots/front-end.jpg" alt="The main menu, kept at 4:3 between the widescreen side bars"> | <img src="docs/screenshots/race-billiards.jpg" alt="Racing along the edge of a billiard table"> |

<p align="center"><sub>Captured from the recompiled game: 1080p internal resolution, widescreen mod on, attract-mode demo races. Menus stay 4:3.</sub></p>

## Features

- **Native recompilation.** The boot loader, the intro and the five race engines (one per language) are
  compiled ahead of time: a race runs at the full 50 Hz with no code left on the interpreter.
- **Widescreen 16:9** (mod `mmv3.widescreen`, off by default). Races show more of the table at
  the sides: the floor and the ground patches are widened, not stretched. Menus, the pre-race
  screen and the Prize Car stay 4:3, and animated side shutters close and open over the picture
  when a race starts and ends.
- **High resolution.** Internal resolution up to 4K and beyond, with the framework's other
  display options (supersampling, anti-aliasing, texture filtering, PGXP).
- **No busy waiting.** The race engine's VSync wait loops are skipped instead of spun
  (`idle_skip_poll_sites` in `game.toml`).
- **Saves** go to native memory cards through the bundled OpenBIOS.
- **Netplay** (experimental) through the framework: two peers stayed in sync in a test on one
  Mac. In netplay the host's widescreen choice applies to every player.

## Status

- The game boots and plays, from the intro and front end to races, in all five languages.
- The German front end is compiled ahead of time. The English, French, Italian and Spanish front
  ends start on the interpreter, then switch to native code as the runtime compiles them in the
  background (about two minutes on first launch). psxrecomp cannot compile them ahead of time
  yet: see [psxrecomp#1130](https://github.com/RetroPortingToolKit/psxrecomp/issues/1130).
- Release kits: [latest release](https://github.com/BenGlut/MicroMachinesV3Recomp/releases/latest). The macOS kit is tested; the Windows and Linux kits are built and checked by CI but not tested with this game yet.

## Playing

### What you need

- Your own **Micro Machines V3 PAL disc** (SLES-00016) as a CUE/BIN image, one data track.
- **macOS** (Apple Silicon, macOS 13 or later), **Windows x64** or **Linux x64**.
- The usual native build tools: CMake, Ninja, Python 3 and a C/C++ compiler (see below).

### First start

1. Download the kit for your system from the
   [latest release](https://github.com/BenGlut/MicroMachinesV3Recomp/releases/latest) and unzip it.
2. Start `Micro_Machines_V3` and point it at your disc.
3. The kit generates the game C from your disc and builds the game under `build-release/`
   (under two minutes on an Apple Silicon Mac).

Later starts go straight to the game. The launcher opens first: choose your controller and
display options, turn on Widescreen on the Mods page if you want it, then start the game.

The kit holds **no game code**: only the runtime setup host, the framework sources and tools,
and OpenBIOS. The first time the front end and each race run, their code is compiled in the
background and cached, so the very first minutes of a new install can run a little slower.

### Build tools used by the kit

- **macOS**: Apple's command line tools (`xcode-select --install`), then
  `brew install cmake ninja`. The kit is not signed: if macOS refuses to open it,
  Control-click it and choose Open.
- **Linux**: CMake, Ninja, Python 3 and gcc/g++ or clang/clang++ from your package manager.
- **Windows**: CMake, Ninja, Python 3 and a C/C++ compiler on `PATH`, or the portable
  toolchain: `python3 psxrecomp/psxrecomp_cli.py ensure-toolchain`.

## Building from source

You need CMake, Ninja, a C/C++ compiler and Python 3.11 or newer. The first-time setup is
described in [psxrecomp's GETTING_STARTED](https://github.com/RetroPortingToolKit/psxrecomp/blob/master/docs/GETTING_STARTED.md).

```bash
git clone --recursive https://github.com/BenGlut/MicroMachinesV3Recomp.git
cd MicroMachinesV3Recomp
python3 psxrecomp/psxrecomp_cli.py generate --config game.toml --project-root . \
  --disc "/path/to/Micro Machines V3 (Europe) (En,Fr,De,Es,It) (EDC).cue"
python3 psxrecomp/psxrecomp_cli.py rebuild --config game.toml --project-root . \
  --build-dir build-release --no-pgo
```

- `generate` checks the disc, writes the game C to `generated/`, then compiles the overlays
  listed in `aot/overlays.json` ahead of time. Expect from several minutes to a couple of hours
  on the first run, depending on the machine.
- On a 16 GB machine keep `PSXRECOMP_AOT_WORKERS` low (2 to 4): each worker can use several GB.
- `generated/` stays local (gitignored): never commit it.

### macOS

Tested on Apple Silicon with Apple clang and Homebrew CMake and Ninja:

```bash
xcode-select --install          # Apple clang
brew install cmake ninja
```

Rendering is OpenGL on Metal.

## Framework

The `psxrecomp` submodule points to
[BenGlut/psxrecomp, branch `micro-machines-v3`](https://github.com/BenGlut/psxrecomp/tree/micro-machines-v3):
upstream `master` plus these pull requests, still open upstream at the time of writing.

| Pull request | What it does for this game |
|---|---|
| [#1126](https://github.com/RetroPortingToolKit/psxrecomp/pull/1126) | Sizes PS-X EXE images by `t_size`, so the overlays can be compiled ahead of time |
| [#1115](https://github.com/RetroPortingToolKit/psxrecomp/pull/1115) | Keeps a branch and its delay slot together at the text-floor split (German race engine) |
| [#1123](https://github.com/RetroPortingToolKit/psxrecomp/pull/1123) | Animated widescreen side shutters and a fixed 4:3 frame for menus |
| [#1074](https://github.com/RetroPortingToolKit/psxrecomp/pull/1074) | Widescreen culling through `sxy_read_sites` |
| [#1122](https://github.com/RetroPortingToolKit/psxrecomp/pull/1122) | Skips audited VSync(-1) poll waits |
| [#1117](https://github.com/RetroPortingToolKit/psxrecomp/pull/1117) | Re-pins OpenBIOS with the save-file fix, so the game's saves show up |
| [#1070](https://github.com/RetroPortingToolKit/psxrecomp/pull/1070) | CD-ROM command latency |
| [#1071](https://github.com/RetroPortingToolKit/psxrecomp/pull/1071) | CD-ROM seek time before a read |

The submodule moves back to upstream once these are merged.

**Release kits** are built from the `release` branch, whose submodule points to
[BenGlut/psxrecomp, branch `micro-machines-v3-kit`](https://github.com/BenGlut/psxrecomp/tree/micro-machines-v3-kit).
Upstream psxrecomp retired self-compile kits on 2026-12-05 (players now get a compiled game,
which would ship game code), so that branch starts from the last framework that still builds
them (the one [Micro Maniacs Recompiled](https://github.com/BenGlut/MicroManRecomp) uses) and
carries the same fixes, except the CD-ROM seek time (#1071).

## Repository layout

| Path | Contents |
|---|---|
| `game.toml`, `game_options.toml` | Title configuration: disc, recompiler, runtime, widescreen, controller, netplay |
| `seeds/`, `aot/overlays.json` | Function seeds and the ahead-of-time overlay profile |
| `mods/plugins/` | Game plugins: `mmv3_widescreen.c`, `mmv3_netplay.c` |
| `mods/preloaded/packages/` | Mod packages shown in the launcher (`mmv3.widescreen`) |
| `symbols.toml`, `psx_symbols.h` | Progressive symbol map |
| `packaging/` | Release recipe and Linux desktop entry |
| `scripts/`, `tools/` | Helper scripts |
| `docs/screenshots/` | The screenshots above |
| `assets/` | App icon |
| `psxrecomp/`, `recomp-ui/` | Framework submodules |

### Symbols

`symbols.toml` → `python3 tools/sync_symbols.py` → `psx_symbols.h` (`PSX_FN_*`).
See `psxrecomp/docs/SYMBOLS.md`.

## Credits

- The original game: Codemasters, 1997.
- The framework: [psxrecomp](https://github.com/RetroPortingToolKit/psxrecomp) and the launcher
  interface [recomp-ui](https://github.com/RetroPortingToolKit/recomp-ui), both by
  RetroPortingToolKit.
- The bundled BIOS: OpenBIOS (MIT), from the [PCSX-Redux](https://github.com/grumpycoders/pcsx-redux) project.
- Sister project: [Micro Maniacs Recompiled](https://github.com/BenGlut/MicroManRecomp).

## Legal

- You must own the original game.
- Disc images, BIOS dumps and saves are gitignored and must never be committed.
- `generated/` (the recompiled game C) and `.cache/` (bytes read from the disc) are **not**
  committed: they are derived from the copyrighted disc. This repository holds only
  configuration, mods, screenshots and the framework pins.
- The runtime uses the bundled MIT OpenBIOS; no retail BIOS is needed or redistributed.
- This is a fan project, not affiliated with or endorsed by Codemasters. Micro Machines is a
  trademark of its respective owner. Screenshots show the original game as recompiled here.

<!-- retcomm-readme-raid -->
---

<p align="center">
  <sub><b>R.A.I.D. — Retro AI Development</b> · a Discord for AI-assisted retro reverse-engineering, decomp &amp; recomp</sub>
</p>

<p align="center">
  <a href="https://discord.gg/Ad9BwSzctP"><img src=".github/raid-discord.png" alt="Join the Retro AI Development (R.A.I.D.) Discord" width="200"></a>
</p>
<!-- /retcomm-readme-raid -->
