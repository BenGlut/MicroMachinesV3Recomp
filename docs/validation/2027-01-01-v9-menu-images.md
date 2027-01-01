# Nested menu artwork and blend-class contours

Verified on WALL-E, MacBook Pro M1, 16 GiB. Private European disc inputs and all pictures/build products stay outside Git. This is a work-branch result, not a released kit.

## Causes and correction

- Name-entry glyphs already have matching two-pass RGBA files and are selected in mode 1 with the expected palette. The old alpha outline clipped rounded corners beside STP pixels. The new alpha keeps all old coverage and tags added STP/opaque corners as 128/255; native blend ownership is retained. The renderer already supports these tags. Original distressed letter cuts remain.
- Valid outer DAT chunks were treated as image-free whenever their own first bytes were not a TIM header. PRESENT.DAT entry zero instead contains seven raw font/graphics blocks with 312 embedded TIMs. Discovery now scans each bounded raw chunk and rejects incomplete image data. Version-eight enumeration is preserved for incremental upgrades.
- The pre-race blue frame reads atlas CRC 3c4e34b6, rectangle (862,0,18,93 words), CLUT (832,15), palette CRC 6ae6456d. The old runtime trace misses its draw at page (832,0), UV (120,0); the source is inside the formerly skipped block. Both two-pass RGBA and indexed files now exist. Matched before/after pictures show rounded frame corners instead of native stair steps.
- The purple V3 wallpaper already selects its matching two-pass colour image, c3f478c1/160bad91. It is not a missing-image case. Further aesthetic changes to it are not yet proven.

## Generation, tests and actual play

Tool and launcher versions are both 9. The private incremental upgrade finishes in 102.45 seconds, both passes on Apple M1, 7400 files versus 7227. Every one of the 7227 measured-reference PNGs is byte-identical to the untouched original v8 pack. The first private-copy upgrade was correctly refused because 635 copy timestamps exceeded its manifest by three seconds; the successful retry used the untouched, byte-verified source. No protection threshold was changed.

The generator self-test, launcher test (stdin held open and cancellation), and three nested-source synthetic tests pass. Added contour tests retain old coverage and verify the STP class of every added synthetic corner. Existing damage guards and legacy outline checks remain unchanged. Repository checks pass.

A cold launch with the complete v9 pack and the locally integrated row-upload engine shows the corrected frames and HD portraits. A genuine 45.013-second PAL HD100 race yields 99.505 pictures/s, 49.786 fields/s, max interval 15.843 ms, zero intervals above 50 ms, zero output underruns, CoreAudio clock 100.024%. Start/end pictures show the car and race clock 09.74 to 54.62. This matches the earlier approximately 99.5-picture/s candidate. Game volume was zero: software continuity, not an acoustic listening test.

Two full-window 1920x1440 sets of forty map pictures retain 33 counted black artwork pixels throughout and all four blue panels. Intermediates: 5 and 7; readback cadence is not a speed test. Native game bytes and geometry are unchanged.

Private evidence: reprise/full-v9-live-01/frame-corner-before-after.jpg, portraits.png, race-review.jpg, race-1/result.json and sequence-{1,2}.json; font-alpha-cold-04/letters-pair-cold.jpg; menu-provenance-01/ draw traces and source matches. The local portrait engine commit remains 1acccd5c on wip/mmv3-menu-rows-20270101, not pushed. No Windows/Linux/M4 menu-pack claim is made. The companion nine-language original-letter-style note is prepared in a separate local site checkout, not published.
