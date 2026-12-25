<h1 align="center">Micro Machines V3 Recompiled</h1>

<p align="center">
  <b>The 1997 PlayStation classic, running as a native game on your computer.</b><br>
  High resolution, 16:9 widescreen, a steady 50 Hz. Built from <i>your own</i> disc.
</p>

<p align="center">
  <a href="https://github.com/BenGlut/MicroMachinesV3Recomp/releases/latest"><img src="https://img.shields.io/github/v/release/BenGlut/MicroMachinesV3Recomp?label=download&style=for-the-badge&color=2f6fd6" alt="Download the latest release"></a>
  <a href="https://github.com/BenGlut/MicroMachinesV3Recomp/releases"><img src="https://img.shields.io/github/downloads/BenGlut/MicroMachinesV3Recomp/total?style=for-the-badge&color=555" alt="Downloads"></a>
</p>

<p align="center">
  <img src="docs/screenshots/race.gif" alt="A demo race along the edge of a billiard table, recompiled, in 16:9" width="860">
</p>

> [!IMPORTANT]
> **You need your own copy of the game.** This project contains no game code or data. On the
> first start, the game is built on your computer from your disc image.

## Contents

- [Play in four steps](#play-in-four-steps)
- [Once it is installed](#once-it-is-installed)
- [Troubleshooting](#troubleshooting)
- [Screenshots](#screenshots)
- [Features](#features) and [status](#status)
- For developers: [building from source](#building-from-source), [framework](#framework),
  [repository layout](#repository-layout)
- [Credits](#credits), [license](#license) and [legal](#legal)

## Play in four steps

### 1. Download the game for your system

| <img src="https://img.shields.io/badge/-macOS-000000?style=flat-square&logo=apple&logoColor=white" alt="macOS"> | <img src="https://img.shields.io/badge/-Windows-0078D6?style=flat-square&logo=windows&logoColor=white" alt="Windows"> | <img src="https://img.shields.io/badge/-Linux-FCC624?style=flat-square&logo=linux&logoColor=black" alt="Linux"> |
|:---:|:---:|:---:|
| Apple Silicon (M1 or newer), macOS 13+ | Windows 10 / 11, 64-bit | x64 |
| `…-macos-arm64.zip` | `…-windows-x64.zip` | `…-linux-x64.zip` |
| **Tested** | Built and checked automatically, not yet played | Built and checked automatically, not yet played |

All three are on the **[latest release page](https://github.com/BenGlut/MicroMachinesV3Recomp/releases/latest)**
(about 55 MB). Unzip it into a folder of its own, for example `Documents/Micro Machines V3`.

### 2. Have your disc image ready

You need the **European (PAL) disc, SLES-00016**, as a **CUE + BIN** image (a `.chd` works too):

```
Micro Machines V3 (Europe) (En,Fr,De,Es,It) (EDC).cue
Micro Machines V3 (Europe) (En,Fr,De,Es,It) (EDC).bin
```

To make one from your own disc, use [redumper](https://github.com/superg/redumper) with a CD
drive. Keep the `.cue` and the `.bin` side by side.

### 3. Install the build tools (once)

The game is compiled on your computer, so it needs a C compiler and a few tools. You do this
only once.

| System | What to do |
|---|---|
| **macOS** | Open **Terminal** and run the two lines below. The first one opens an Apple installer: click *Install*. The second needs [Homebrew](https://brew.sh). |
| **Windows** | Nothing: on the first start, the setup offers to download a portable toolchain (CMake, Clang, Python) for you. |
| **Linux** | Install `cmake`, `ninja`, `python3` and `gcc`/`g++` (or `clang`) from your package manager. |

```bash
xcode-select --install
```

```bash
brew install cmake ninja
```

### 4. Start the game and let it build itself

1. In the folder you unzipped, open **`Micro_Machines_V3`** (`Micro_Machines_V3.exe` on Windows).
2. The **First-run setup** opens:
   - **PlayStation BIOS**: leave it as it is. The free OpenBIOS is included; no BIOS file needed.
   - **Disc image**: click **Browse Disc** and choose your `.cue` file.
   - Click **Generate & rebuild…**
3. Wait while the game is built: about **2 minutes** on an Apple Silicon Mac. The launcher then
   restarts by itself.
4. Click **▶ PLAY**. Enjoy!

<p align="center">
  <img src="docs/screenshots/first-run-setup.png" alt="The First-run setup: BIOS (optional), disc image, Generate & rebuild" width="620">
</p>

> [!TIP]
> **macOS says the app "cannot be opened" or "is damaged"?** The download is not signed by
> Apple. In Terminal, run this once on the folder you unzipped (adjust the path), then open
> the game again:
> ```bash
> xattr -dr com.apple.quarantine ~/Documents/"Micro Machines V3"
> ```

## Once it is installed

- **Start the game**: open `Micro_Machines_V3` again; it goes straight to the launcher.
- **Widescreen 16:9**: launcher → **Mods** → turn on *Widescreen*.
- **More cars in Challenge**: launcher → **Mods** → turn on *More cars in Challenge* and pick 6, 7
  or 8 cars (the original game races 5).
- **Race zoom**: launcher → **Mods** → turn on *Race zoom* and pick the zoom a race starts with.
  During a race, **Select** switches between Close, Normal and Far.
- **Hidden stages**: launcher → **Mods** → turn on *Hidden stages*. Once ROCK HARD is won, the
  Challenge group list shows SECRET 1, SECRET 2 and SECRET 3; **Select** on that list switches
  back to the first three groups.
- **Golden Grommet cup**: launcher → **Mods** → turn on *Golden Grommet cup*. Every Challenge
  group is then raced as a points cup, with the standings after each race.
- **Resolution, filtering, controllers**: launcher → **Settings**. Tick *Skip launcher on
  boot* to go straight into the game next time.
- **3 to 8 controllers**: launcher → **Settings** → **General** → **Input** → turn on *Multitap*
  (leave *Multitap analog* off), then give each player a controller. In the game's MULTI PLAYER
  and TEAMS menus, move to the ► arrow and press Cross to add cars, then choose OK.
- **Your saves** (`card1.mcd`, `card2.mcd`) live in `build-release/saves`, inside the kit's folder.
  If that folder does not exist, look in `saves` at the top of the kit's folder.
- **The first minutes are a little slower**: menus and each new circuit are compiled in the
  background the first time you see them, then cached.
- **A new version**: unzip it into a new folder and run the setup again with your disc. Then
  quit the game and copy the two card files from the old kit into the new kit's
  `build-release/saves`. Keep the old folder until you have seen your saves in the new version.

## Troubleshooting

<details>
<summary><b>"Native build tools are missing"</b></summary>

Step 3 is not done yet, or a tool is not found. On macOS run both commands of step 3, then
check the tools again from the setup. On Linux check that `cmake`, `ninja`, `python3` and a
C/C++ compiler work in a terminal.
</details>

<details>
<summary><b>The setup does not accept my disc</b></summary>

The game is checked against the European disc SLES-00016. Choose the `.cue` file (not the
`.bin`), keep it next to its `.bin`, and use an unmodified image (Redump format). Other
regions (US, Japan) are not supported.
</details>

<details>
<summary><b>"No portable toolchain found" (Windows)</b></summary>

Turn on the automatic download in the setup: it fetches the portable toolchain (CMake, Clang
and Python) once and keeps it for later starts.
</details>

<details>
<summary><b>Still stuck?</b></summary>

[Open an issue](https://github.com/BenGlut/MicroMachinesV3Recomp/issues) with your system,
the step where it stops, and the last lines shown by the setup.
</details>

<details>
<summary><b>"4 CONTROLLERS ARE REQUIRED" blinks on a dark menu</b></summary>

This is the game's own message: it counts the controllers it can see and there are not enough
for this menu. Turn on *Multitap*, give each player a controller in the launcher's settings, or
press Triangle to go back.
</details>

<details>
<summary><b>Windows only sees four Xbox controllers</b></summary>

Windows' usual Xbox controller interface (XInput) stops at four. Start the game from a Command
Prompt opened in its folder with these lines, which make SDL read each controller by itself:

```bat
set SDL_JOYSTICK_RAWINPUT=1
set SDL_JOYSTICK_RAWINPUT_CORRELATE_XINPUT=0
Micro_Machines_V3.exe
```

Vibration and triggers may behave differently in this mode, so it is not the default. We have
not tested it with this game's kits: reports are welcome.
</details>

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
- **High Frame Rate** (mod `mmv3.high-frame-rate`, off by default, experimental, by Gregware-p).
  The original game already runs most races at 50 steps per second, but halves the rate on the
  restaurant tracks and in multiplayer races with five or more vehicles. The mod keeps all
  of them at 50, for up to eight local players, and can draw interpolated frames in between (100
  to 1000 per second, OpenGL) in races and menus. Three modes, described in
  [tools/hfr](tools/hfr/README.md). Offline only.
- **More cars in Challenge** (mod `mmv3.challenge`, off by default). Single-player Challenge
  races start with up to 8 cars instead of 5: the four original opponents plus the characters
  not already racing, all different. Results, lives and game over work as usual.
- **Race zoom** (mod `mmv3.zoom`, off by default). Three camera distances in races: Close,
  Normal (the original) and Far. Select switches between them during a race. With the far
  camera the game's culling window grows with the picture, so the scenery at the edges is
  still drawn, widescreen included. Netplay matches keep the original camera.
- **Hidden stages** (mod `mmv3.stages`, off by default). The single-player Challenge never visits
  14 of the game's 43 tracks; they only appear in the multiplayer tournaments. Once ROCK HARD is
  won, three secret groups bring 13 of them to the Challenge (SECRET 1: 4 races, SECRET 2: 5,
  SECRET 3: 4), with ROCK HARD opponent speeds. They take the place of BEGINNERS, TRICKY and
  DIFFICULT in the group list (the list has room for 6 groups); Select switches between the two
  pages. Progress is kept in the existing save, in bits the game never uses, so saves stay
  compatible. TOAD RAGE is left out: its computer cars never finish a race.
- **Golden Grommet cup** (mod `mmv3.cup`, off by default, experimental). Every single-player
  Challenge group is raced as a points cup: 10, 8, 6, 5, 4, 3, 2 and 1 points by finishing place, and
  no life is lost after a race. The game's own CURRENT STANDINGS screen, filled with the cup points,
  follows each RACE RESULTS screen. After the last race, first on points wins the group (a tie goes to
  the better place in that race); otherwise the Challenge is over and the game offers to race it
  again. Option *Race order in a group*: *Random* draws a new track order for every cup (the AI
  keeps each track's own difficulty). Option *Tracks in a cup*: *Any Challenge track* races each cup
  on tracks drawn at random, all different, among the 29 tracks of the Challenge (the computer cars
  keep the group's difficulty). Offline only.
- **High resolution.** Internal resolution up to 4K and beyond, with the framework's other
  display options (supersampling, anti-aliasing, texture filtering, PGXP).
- **HD textures made from your disc.** `tools/assets/mmv3_hdpack.py` builds a pack with every texture 4 times
  larger, on your computer, in one command; an optional AI stage smooths them further. See
  [tools/assets](tools/assets/README.md). No picture is included or downloaded.
- **No busy waiting.** The race engine's VSync wait loops are skipped instead of spun
  (`idle_skip_poll_sites` in `game.toml`).
- **Saves** go to native memory cards through the bundled OpenBIOS.
- **Netplay** (experimental) through the framework: two peers stayed in sync in a test on one
  Mac. In netplay the host's widescreen choice applies to every player.

## Status

| | |
|---|---|
| Game | Micro Machines V3, Codemasters, 1997 |
| Disc | Europe (PAL), SLES-00016, `Micro Machines V3 (Europe) (En,Fr,De,Es,It) (EDC)` |
| Languages | English, French, German, Italian, Spanish |
| Framework | [psxrecomp](https://github.com/RetroPortingToolKit/psxrecomp) and [recomp-ui](https://github.com/RetroPortingToolKit/recomp-ui) ([details](#framework)) |

- The game boots and plays, from the intro and front end to races, in all five languages.
- The German front end is compiled ahead of time. The English, French, Italian and Spanish front
  ends start on the interpreter, then switch to native code as the runtime compiles them in the
  background (about two minutes on first launch). psxrecomp cannot compile them ahead of time
  yet: see [psxrecomp#1130](https://github.com/RetroPortingToolKit/psxrecomp/issues/1130).
- The macOS kit is tested; the Windows and Linux kits are built and checked by CI but not
  tested with this game yet.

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
[BenGlut/psxrecomp, branch `micro-machines-v3-20261224`](https://github.com/BenGlut/psxrecomp/tree/micro-machines-v3-20261224):
upstream `master` (2026-12-23) plus these commits:

| Commits | What they do for this game |
|---|---|
| Portable toolchain fallback | Linux/macOS: uses the portable toolchain when native build tools are missing (by Taktloss; not yet proposed upstream) |
| Previous `recomp-image-core` | The newest one does not compile on macOS; fix proposed in [recomp-image-core#12](https://github.com/RetroPortingToolKit/recomp-image-core/pull/12) |
| HD titles and HD menu backdrop | With an HD texture pack (none is included): aligned menu titles, and a map that keeps its detail behind the menus (nine commits by Gregware-p) |
| First-run setup and background overlay compile | Needed by the release kits; upstream retired self-compile kits on 2026-12-05 |
| Wait loops with High Frame Rate | The runtime skips idle waits again when a mod scales the CPU speed; proposed in [#1163](https://github.com/RetroPortingToolKit/psxrecomp/pull/1163) |
| HD texture fixes | No dark line on the edge of a tile ([#1183](https://github.com/RetroPortingToolKit/psxrecomp/pull/1183)); vehicle skins ([#1184](https://github.com/RetroPortingToolKit/psxrecomp/pull/1184)), the whole ground ([#1187](https://github.com/RetroPortingToolKit/psxrecomp/pull/1187)) and the water of the ponds ([#1188](https://github.com/RetroPortingToolKit/psxrecomp/pull/1188)) are replaced too; same brightness as the original ([#1186](https://github.com/RetroPortingToolKit/psxrecomp/pull/1186)) |

Save states made with an earlier framework do not load with this one. Memory card saves are not affected.

The `recomp-ui` submodule points to
[BenGlut/recomp-ui, branch `micro-machines-v3-kit`](https://github.com/BenGlut/recomp-ui/tree/micro-machines-v3-kit):
upstream `master` plus the build tools page of the first-run setup, which upstream removed.
Upstream pulls shared cores as nested submodules: clone with `--recursive`, or run
`git submodule update --init --recursive`.

**Release kits** hold no game code: the player's first start generates the game from their own
disc and builds it. They are built from the `release` branch, with the same framework as `main`.

## Repository layout

| Path | Contents |
|---|---|
| `game.toml`, `game_options.toml` | Title configuration: disc, recompiler, runtime, widescreen, controller, netplay |
| `seeds/`, `aot/overlays.json` | Function seeds and the ahead-of-time overlay profile |
| `mods/plugins/` | Game plugins: `mmv3_widescreen.c`, `mmv3_hfr.c`, `mmv3_challenge.c`, `mmv3_zoom.c`, `mmv3_stages.c`, `mmv3_cup.c`, `mmv3_ladder.c` (track and AI speed lookups shared by stages and cup), `mmv3_netplay.c` |
| `mods/preloaded/packages/` | Mod packages shown in the launcher (`mmv3.widescreen`, `mmv3.challenge`, `mmv3.zoom`, `mmv3.stages`, `mmv3.cup`, and the hidden `mmv3.ladder` they require). `mmv3.high-frame-rate` is generated by `tools/hfr` when the build is configured |
| `symbols.toml`, `psx_symbols.h` | Progressive symbol map |
| `packaging/` | Release recipe and Linux desktop entry |
| `scripts/`, `tools/` | Helper scripts |
| `docs/screenshots/` | The screenshots above |
| `assets/` | App icon |
| `psxrecomp/`, `recomp-ui/` | Framework submodules |

### Symbols

`symbols.toml` → `python3 tools/sync_symbols.py` → `psx_symbols.h` (`PSX_FN_*`).
See `psxrecomp/docs/SYMBOLS.md`.

## Asset tools

[`tools/assets/`](tools/assets/README.md) holds standard-library Python tools that read your own disc and
export the game's assets: textures (PNG), cars, track props and whole track scenes (textured OBJ),
front-end screens and models, FMV (MP4, with ffmpeg), music, speech and sound effects (WAV, MIDI).
They contain no game data, and their output stays on your machine.

## Credits

- The original game: Codemasters, 1997.
- The framework: [psxrecomp](https://github.com/RetroPortingToolKit/psxrecomp) and the launcher
  interface [recomp-ui](https://github.com/RetroPortingToolKit/recomp-ui), both by
  RetroPortingToolKit.
- The bundled BIOS: OpenBIOS (MIT), from the [PCSX-Redux](https://github.com/grumpycoders/pcsx-redux) project.
- The High Frame Rate mod, the HD title and menu backdrop fixes: Gregware-p.
- Sister project: [Micro Maniacs Recompiled](https://github.com/BenGlut/MicroManRecomp).

## License

The code in this repository is licensed under the
[PolyForm Noncommercial License 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0)
(see [LICENSE](LICENSE)), the same license as the [psxrecomp](https://github.com/RetroPortingToolKit/psxrecomp)
framework it builds on. You may use, modify and share it for any noncommercial purpose; selling it
or using it commercially is not allowed. The license covers only the code written for this project:
it grants no rights to the original game, its assets or its trademarks.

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
