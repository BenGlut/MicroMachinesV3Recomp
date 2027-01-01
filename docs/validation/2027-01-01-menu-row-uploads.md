# PAL HD menu investigation, 1 January 2027

Machine: MacBook Pro M1, 16 GiB, macOS 26.2. Private local binaries built from the owner's PAL disc and next-8 engine `981df24d`. No game images, words, instructions or captures are included in this repository. Screenshots, extracted programs and runtime diagnostics stay in the local overnight workspace.

| Defect | Evidence and classification | Current result |
|---|---|---|
| Pre-race character portraits | HD replacements exist. All 109 framed PRERACE.DAT images have replacement keys; the ten entry-zero portrait regions match the original words exactly in VRAM (61,440 words). Before the fix, provenance at (960,416) describes an unmatched 64x1 upload, not the matching 64x96 image. | A separate private runtime variant restores complete-image identity; live screenshot shows HD faces, the 64x96 key is in the pack, and displayed-picture diagnostics rise from 0 to 36. |
| Large character-selection portrait | The same portrait is already smooth in HD and coarse with replacements disabled. | Already displayed; no new generation needed. |
| Name-entry alphabet and names | Original native letters already contain distressed cuts. HD/native screenshots distinguish the original shape from enlargement artifacts. | Exact remaining quality cause is not proven. Do not report every hole as an HD failure. |
| Slanted CHOOSE A CHARACTER title and panel edges | Native/HD comparison shows the title is already visibly enlarged and smoothed; some stair steps remain. | HD is displayed; the cause of the remaining edge defects is not proven. |
| Pre-race V3 wallpaper, frames, names and PRESS START | Coarse elements remain around the corrected portraits. | Not corrected; exact remaining provenance is not proven. |

The verified menu animation chain is documented in `docs/functions/checked.tsv`: 80160EA4 → 80160674 → 80161520 and LoadImage 8017A0B4. The table stride is 12 bytes; the destination RECT is at descriptor +20. Those functions do not prove the separate race executable's portrait path by themselves.

## Isolated runtime experiment

`engine-proposals/verified-row-uploads.patch` is a proposal against engine `981df24d`, **not applied by this game's build**. It must be integrated and tested in the shared engine before a game pin can use it. It does not change a shader or embed title coordinates or game data. It accumulates at most 256 adjacent single rows of at most 256 words, finds a complete pack key, rechecks every current native VRAM word, then grants that exact rectangle normal upload provenance. A gap, changed geometry, reset or complete upload breaks the candidate. A matching complete image resets the accumulator. CRC is accumulated incrementally in explicit little-endian order, avoiding quadratic rehashing.

The initial private variant compiled and passed accumulator boundary tests. A fresh launch with the original 7,227-image, two-pass pack visibly changed the same pre-race portraits from native pixels to HD; no new reference files were present. The race starts after START, and an actual gameplay screenshot was recorded. This proves launch/rendering, **not race pacing or audible sound quality**. The first metadata-only experiment (14 reference images) produced no improvement and those newly created experimental files were removed. Both complete pack images already existed, so no missing artwork was generated.

The optimized incremental-CRC variant was recompiled sequentially at nice priority, its release-flag unit checks passed, and a second fresh launch reproduced the HD portraits: complete 64x96 key resident, 36 displayed-picture applications, no reference images loaded. The PNG and diagnostics were saved privately.

## Verified local engine integration and M1 regression

The proposal was subsequently integrated into a separate local engine worktree, branch `wip/mmv3-menu-rows-20270101`, commit `1acccd5c` based on `981df24d`. The game pin in this repository is unchanged; the engine branch has not been pushed. The rebuilt private game uses that committed runtime source and unchanged generated game objects/dependencies. Seven relevant texture unit executables pass; real OpenGL checks pass 524/524 and 473/473 in two modes, plus 19/19 native-reference checks. This is the relevant texture subset, not the entire engine suite.

Two genuine 45-second PAL HD100 races on this Mac yield 99.513 and 99.524 displayed pictures/s, and 49.779 and 49.773 emulated fields/s. Both have zero presentation intervals above 50 ms and zero audio-output underruns; CoreAudio clock ratios are 100.009% and 99.998%, above the unchanged 95% guard. Start/end captures show the running race. Game volume was zero, so this measures software audio continuity without an acoustic listening claim. The unmodified four-commit candidate yields 99.509/99.529 pictures/s; locally rebuilt 0.13.0 yields 99.518/99.515 in the same conditions. The portrait fix therefore preserves measured race speed and audio consumption on this M1. Earlier failed/dummy-clock attempts are retained but are not accepted race evidence.

Letters: verified glyph rendering, source hashes and palette show that the visible font images exist in the two-pass pack. Original artwork already contains distressed cuts. A private blend-class contour experiment is not yet a validated quality fix. Remaining wallpaper/frame provenance and improvement are not proven. Windows, Linux and M4 have not been tested; no release or kit is published.
