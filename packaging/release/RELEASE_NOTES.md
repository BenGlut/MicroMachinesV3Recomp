Micro Machines V3 Recompiled: a self-compile kit for Linux x64, Windows x64 and macOS (Apple Silicon).

**No game code, no disc.** On first start, choose your own Micro Machines V3 PAL disc (SLES-00016, CUE/BIN). The kit generates the game C from it and builds the game on your machine, then later starts go straight to the game.

- macOS (Apple Silicon) is tested. The Windows and Linux kits are built and checked by CI but not tested with this game yet: reports are welcome.
- Widescreen 16:9 is in the launcher's Mods page (off by default).
- More cars in Challenge is in the launcher's Mods page too (off by default): single-player Challenge races with 6, 7 or 8 cars instead of 5, each opponent a different character.
- Race zoom is in the Mods page too (off by default): Close, Normal or Far camera in races, and Select switches between them during a race.
- Hidden stages is in the Mods page too (off by default): three SECRET groups in the Challenge once ROCK HARD is won, with the 13 tracks the single-player Challenge never visits.
- High Frame Rate is in the Mods page too (off by default, experimental): every race at the game's full speed of 50 steps per second, and interpolated frames in between for smoother races and menus.
- Golden Grommet cup is in the Mods page too (off by default): every Challenge group raced as a points cup, with the standings after each race, in the original or a random track order, on the group's tracks or on any Challenge track.
- HD Textures (from your disc) is in the Mods page too (off by default): the launcher makes an HD texture pack from your own disc.
- Up to 8 players: two multitaps can be enabled in Settings → General → Input → Multitap (off by default).
- Overlays (front end and races) are compiled in the background the first time they run, then cached: the very first menus and race of a new install may run a little slower.

See the README for what you need and the build tools the kit uses.

**Updating from an older kit?**

- Your memory cards (`card1.mcd`, `card2.mcd`) are in `build-release/saves`, inside the kit's folder; if that folder does not exist, look in `saves` at the top of the kit's folder. Run the setup of the new kit, quit the game, then copy the two files from the old kit into the new kit's `build-release/saves`. Keep the old folder until you have seen your saves in the new version.
- **Save states made before 0.9.0 do not load.** Save your progress on the memory card before any update.

**Changes in 0.11.0:**

- **HD textures with one switch.** Turn on *HD Textures (from your disc)* in the launcher's **Mods** page. The launcher makes the pack on your computer, with a progress bar and a Cancel button: a few minutes, once. Then press Play. OpenGL renderer, internal resolution 4x or more. [How it looks and how it works](https://github.com/BenGlut/MicroMachinesV3Recomp#hd-textures).
  - The method, **TwinPass HD**, works in two passes: a clean-up that rounds the outlines (2 times larger), then an AI that smooths the clean picture (2 times larger again). Small letters stay readable.
  - Pass 2 downloads [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.5.0) once (about 50 MB) from its own release page and checks the file. It needs a graphics card with Vulkan or Metal. Without a connection or a suitable card, the pack is made with pass 1 only.
  - The colours now match the original: the AI of pass 2 moved flat colours by up to 9 levels out of 255, now 1 at most in the flat areas measured.
  - A pack made by hand is never changed: move it away first if you want the automatic one. A pack made with the 0.10.0 tool is made again once.
  - No picture is included in the kit. Tested on macOS; on Windows and Linux the tool is checked by CI, but the switch has not been tried in the game yet.
- **The whole HD pack is loaded at the start** (by Gregware-p, proposed to psxrecomp as [#1180](https://github.com/RetroPortingToolKit/psxrecomp/pull/1180)). HD textures are kept compressed in memory: all 6010 pictures take 320 MiB, where 2395 filled 512 MiB before.
- New README: what the project adds, the HD method explained with an animation, and the contributors.

**Changes in 0.10.0:**

- **HD textures, made from your own disc.** A new tool, `tools/assets/mmv3_hdpack.py`, is included in the kits. One command reads your CUE/BIN and writes an HD texture pack with every texture 4 times larger, on your computer. Nothing is downloaded and no picture is included in the kit. [How to use it](https://github.com/BenGlut/MicroMachinesV3Recomp/blob/main/tools/assets/README.md).
  - An optional second stage runs [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.5.0) (a separate download) on the clean result of the first one. Curves, lettering and drawings come out smoother.
  - Turn on **HD Texture Packs** in the launcher's **Mods** page. OpenGL renderer, internal resolution 4x or more.
  - Movies, including the moving portraits before a race, and flat-coloured surfaces do not change.
- With an HD texture pack: no more thin dark line on the edge of ground tiles, no lighter squares on the ground, and the vehicles, the whole ground and the water of the ponds use the pack. These fixes are proposed to psxrecomp ([#1183](https://github.com/RetroPortingToolKit/psxrecomp/pull/1183), [#1184](https://github.com/RetroPortingToolKit/psxrecomp/pull/1184), [#1186](https://github.com/RetroPortingToolKit/psxrecomp/pull/1186), [#1187](https://github.com/RetroPortingToolKit/psxrecomp/pull/1187), [#1188](https://github.com/RetroPortingToolKit/psxrecomp/pull/1188)).

**Changes in 0.9.0:**

- New mod **High Frame Rate** (`mmv3.high-frame-rate`, Visual, experimental), by Gregware-p. The original game runs most races at 50 steps per second, but halves that on the four restaurant tracks and in multiplayer races with five or more vehicles. Three modes:
  - *Restaurant fix only*: full speed on the restaurant tracks.
  - *50 FPS in all races*: full speed everywhere, with up to 8 local players.
  - *50 FPS + interpolation*: the same, plus extra frames drawn in between, in races, menus or both. The default target is 100 FPS; the other targets go from 150 to 1000. OpenGL only.
  - Offline play only: the mod is switched off by itself in netplay. Each timing keeps its own save states. Interpolation can leave artifacts around fast-moving edges and may add latency.
- The mod is still under development, and its author has not finished checking this version. If something looks wrong, switch it off in the Mods page and open an issue. Tested in game (macOS): a restaurant track in all three modes, 8 cars in 16:9, a cup, save states, and an 8-player TEAMS race. With interpolation, races and the cup stay at full speed; about 60 to 100 frames per second were drawn on a busy Mac. In the first races of a new install the speed can drop while overlays compile.
- **HD texture packs** (fixes by Gregware-p): when a pack replaces them, menu titles keep their letters aligned and the map keeps its detail when a menu opens over it (OpenGL). No pack is included; without one, nothing changes.
- The kits now use the current psxrecomp framework, the same one as the repository's `main` branch.
- psxrecomp: idle waits were no longer skipped when a mod scales the CPU speed, which slowed High Frame Rate races down; fixed here and proposed as #1163.

**Changes in 0.8.0:**

- **Eight controllers** (fixes by Gregware-p, proposed to psxrecomp as #1146, #1147 and #1148): the kits now keep the controller settings of all eight players (before, only five) and read two multitaps the way the console does when a game polls them every frame.
- The README explains how to play with 3 to 8 controllers, and what to try when Windows only sees four Xbox controllers.

**Changes in 0.7.0:**

- **Golden Grommet cup: any Challenge track.** New option *Tracks in a cup* on the cup (Mods page): *Any Challenge track (random)* races every cup on tracks drawn at random, all different, among the 29 tracks of the Challenge, so a BEGINNERS cup can visit ROCK HARD tracks; the computer cars keep the group's difficulty. *The group's tracks* stays the default. Tested in game (macOS, English): a whole BEGINNERS cup on four drawn tracks, won, then a new draw for TRICKY.
- **Golden Grommet cup: right portrait.** The character movie beside the CURRENT STANDINGS now shows the cup leader, and a won cup's group-completed screen shows the player (before, both kept the last race's winner). Tested in game (macOS, English): a whole BEGINNERS cup won without winning its last race, final standings and congratulations screen.

**Changes in 0.6.0:**

- **Golden Grommet cup: random track order.** New option *Race order in a group* on the cup (Mods page): *Random* draws a new order of the group's tracks for every cup; *Original* stays the default. The computer cars keep each track's own difficulty. Hidden stages and the cup now share one small internal package (`mmv3.ladder`, switched on automatically by the mods that need it), so both can be used together. Tested in game (macOS): a whole BEGINNERS cup in English played in a random order, then a new order for the next group; the draw in French; the hidden stages unchanged (SECRET 1 still starts on its first track). Known issue, unchanged: when a cup is won without winning its last race, the standings and group-completed screens can show another character's portrait above the player's name.
- Development: the repository's `main` branch now follows the current psxrecomp framework (the kits stay on the kit framework, see the README).

**Changes in 0.5.0:**

- New mod **Golden Grommet cup** (`mmv3.cup`, Gameplay, experimental): every single-player Challenge group is raced as a points cup. Each race gives 10, 8, 6, 5, 4, 3, 2 or 1 points by finishing place and no life is lost after a race; the game's own CURRENT STANDINGS screen, filled with the cup points, follows each RACE RESULTS screen. After the last race, first on points wins the group (a tie goes to the better place in that race); otherwise the Challenge is over and the game offers to race it again. Offline play only. Tested in game (macOS): a whole BEGINNERS group lost (final standings, then the game's Game Over and the offer to race again) and won (group completed, next group starts) in English; the standings in French, German, Italian and Spanish; and 8 cars with More cars in Challenge (eight standings rows, every opponent scored separately). Known issue: when a cup is won without winning its last race, the standings and group-completed screens can show another character's portrait above the player's name.
- **Up to 8 players** (contributed by Gregware-p): the game is built for two multitaps (8 players). Normal pads stay the default; enable **Multitap** in Settings → General → Input for 3 to 8 local players, and leave *Multitap analog* off. With Multitap on, a held direction can occasionally skip a menu choice (a framework limit), so turn it off again for 1 and 2 players. Tested here: solo, local 2 players and 2-player netplay with Multitap off; 8 controllers were tested by the contributor.
- The repository now has a license: PolyForm Noncommercial 1.0.0, the same as psxrecomp. It covers this project's code only, not the game.
- New asset tools in the repository (`tools/assets/`, not in the kits): export the textures, cars, track scenes, front end, FMV, music and sounds from your own disc.

**Changes in 0.4.0:**

- New mod **Hidden stages** (`mmv3.stages`, Gameplay, experimental): no track was cut from the game, but 14 of its 43 tracks only appear in the multiplayer tournaments. Once ROCK HARD is won, the Challenge group list shows SECRET 1, SECRET 2 and SECRET 3 (4, 5 and 4 races) with 13 of them, raced at ROCK HARD speed. The list can show six groups, so the secret groups take the rows of BEGINNERS, TRICKY and DIFFICULT; Select on the group list switches between the secret groups and the original ones. Progress in the secret groups is kept in save bits the game never uses, so saves stay compatible with and without the mod. TOAD RAGE is left out: the computer cars never finish it. Offline play only. Tested in game: the list, Select and the first race in all five languages, and a whole SECRET 1 group to its congratulations screen in English.

**Changes in 0.3.0:**

- New mod **Race zoom** (`mmv3.zoom`, Visual, experimental): three camera distances in races, Close, Normal (the original) and Far. Choose the one a race starts with in the Mods page (Far by default); during a race, Select switches to the next one with a short transition. With the far camera the game's culling window grows with the picture, so the scenery at the edges is still drawn, in 4:3 and in widescreen. Menus, the pre-race screen and the results keep the original view. Tested in all five languages. Netplay matches keep the original camera.

**Changes in 0.2.0:**

- New mod **More cars in Challenge** (`mmv3.challenge`, Gameplay, experimental): a single-player Challenge race starts with up to 8 cars, you and up to 7 computer opponents. The game normally races 5. The four original opponents stay; the extra ones are the characters not already in the race, so all eight are different. The race, the results (1st to 8th), lives and game over work as usual, in all five languages. Choose 5 (original), 6, 7 or 8 cars.
- README: a step-by-step guide to install and play.

**Changes in 0.1.1:** the kits no longer carry an unused copy of the recompiler (psxrecomp/overlay_toolchain/psxrecomp-game.exe and psxrecomp-bios.exe) that could not start without its DLLs.
