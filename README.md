# No Ads Arcade

Free phone games with no ads and no purchases, served with GitHub Pages.

- `index.html`: the store page
- `laser-legion/`: a squad runner
- `saucer-stand/`: a flying saucer tower defense
- `sw.js`: offline play for the whole site
- `tools/build_game.py`: turns a game page made in Claude into an installable page

## Add a game

1. Build its folder with `tools/build_game.py`, then add a `manifest.webmanifest` and icons.
2. Copy the `<section class="game">` block in `index.html`.
3. Add the new files to `FILES` in `sw.js` and raise the number in `CACHE`.

When you update any image, icon or font, raise the number in `CACHE`.

The Anton font is used under the SIL Open Font License. No license is granted for the rest of this repository.
