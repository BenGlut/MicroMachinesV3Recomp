# Functions of the game

A directory of the functions of the original program: where each one is, a proposed name, its role and what it does. It is here so that nobody has to read the same code twice.

| File | Functions |
|---|---|
| [`MICROENG.tsv`](MICROENG.tsv) | 1130 |
| [`Menus.tsv`](Menus.tsv) | 525 |

- **`main`** is the program the console starts; another name is a part the game loads later. Addresses are those of the European disc this project uses (see `game.toml`).
- **These rows come from an automatic reading and most are not checked.** `confidence` (0 to 100) is the reader's own opinion, not a measure. Take a row as a lead and look at the code before you rely on it.
- **`checked` = yes** only for a function a person or a test confirmed. Put those in `checked.tsv` (address, name, note): they win when the list is made again. Names used by the build stay in [`symbols.toml`](../../symbols.toml).
- **`sends a picture`** says whether the function passes a picture to the video memory; empty = not asked.
- The list grows: it holds the functions read so far, not the whole game.
- No code or data of the game is here.

Search it with `grep`, for example `grep -i texture docs/functions/*.tsv`.
