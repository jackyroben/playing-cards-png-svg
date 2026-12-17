# Free playing cards PNG & SVG — card game assets

Seven free playing card deck designs for solitaire, poker, blackjack, educational projects and card game development. **413 original card graphics** (59 per deck), available as individual SVG and 2× PNG graphics, with spritesheets and JSON atlases. Licensed CC BY 4.0.

[Official playing card resource library and PNG downloads](https://reussite-carte.com/ressources-cartes/) · [Free Itch.io asset pack](https://reussit-ecarte.itch.io/free-playing-cards)

![Classic French playing cards sprite sheet](previews/classic-french-playing-cards.svg)

## Install with npm

The complete collection is also available as the [playing-cards-png-svg npm package](https://www.npmjs.com/package/playing-cards-png-svg):

```sh
npm install playing-cards-png-svg
```

The package contains all seven decks under `cards/<deck>/<format>/`. It replaces the original package name `reussite-carte-playing-cards`; use the new name for future installations and updates.

## Download playing card assets

| Deck style | PNG ZIP (2×) | SVG ZIP | Preview |
| --- | --- | --- | --- |
| Classic French | [PNG ZIP](png/classic-french-playing-cards-png.zip?raw=true) | [SVG ZIP](decks/classic-french-playing-cards-svg.zip?raw=true) | [Sprite sheet](previews/classic-french-playing-cards.svg) |
| Minimalist | [PNG ZIP](png/minimalist-playing-cards-png.zip?raw=true) | [SVG ZIP](decks/minimalist-playing-cards-svg.zip?raw=true) | [Sprite sheet](previews/minimalist-playing-cards.svg) |
| Vintage | [PNG ZIP](png/vintage-playing-cards-png.zip?raw=true) | [SVG ZIP](decks/vintage-playing-cards-svg.zip?raw=true) | [Sprite sheet](previews/vintage-playing-cards.svg) |
| High contrast | [PNG ZIP](png/high-contrast-playing-cards-png.zip?raw=true) | [SVG ZIP](decks/high-contrast-playing-cards-svg.zip?raw=true) | [Sprite sheet](previews/high-contrast-playing-cards.svg) |
| Four-color suits | [PNG ZIP](png/four-color-playing-cards-png.zip?raw=true) | [SVG ZIP](decks/four-color-playing-cards-svg.zip?raw=true) | [Sprite sheet](previews/four-color-playing-cards.svg) |
| Large index | [PNG ZIP](png/large-index-playing-cards-png.zip?raw=true) | [SVG ZIP](decks/large-index-playing-cards-svg.zip?raw=true) | [Sprite sheet](previews/large-index-playing-cards.svg) |
| Pixel art | [PNG ZIP](png/pixel-art-playing-cards-png.zip?raw=true) | [SVG ZIP](decks/pixel-art-playing-cards-svg.zip?raw=true) | [Sprite sheet](previews/pixel-art-playing-cards.svg) |

Each ZIP contains 52 card faces, two jokers, three card backs, an empty slot, a foundation marker, a sprite sheet, JSON atlas and license. Court ranks use French indices **V/D/R** (equivalent to J/Q/K). These are not English-indexed decks.

## PNG playing card images

Download the pre-rendered PNG ZIPs directly from the table above. Each includes 59 individual PNG graphics, a PNG sprite sheet, a scaled JSON atlas and attribution files. All seven packages passed automated archive and image validation. For other resolutions, use the [free browser-based PNG exporter](https://reussite-carte.com/ressources-cartes/). The export is reproducible with `scripts/export_png.py` and the [build workflow](.github/workflows/build-png.yml).

## Use in a card game

1. Download a ZIP and extract it to your game's assets directory.
2. Load an individual SVG or PNG, or use the included `spritesheet.svg` or `spritesheet.png` with `atlas.json` for sprite coordinates.
3. For PNG-only engines, choose the PNG ZIP and use the dimensions in its atlas.
4. Include appropriate attribution in your credits.

Example HTML (after extracting a deck into `assets/cards/`):

```html
<img src="assets/cards/S-A.svg" alt="Ace of spades" width="120" height="180">
```

The file identifiers use suit prefixes S (spades), H (hearts), C (clubs), D (diamonds). Court ranks are V, D and R. Read the atlas for dimensions and filenames rather than assuming every deck has the same layout.

## License and attribution

Card graphics: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). Commercial and non-commercial reuse and adaptation are permitted under the license terms. Give appropriate credit, link to the license, and indicate modifications.

Suggested credit: Playing card graphics by [Réussite Carte](https://reussite-carte.com/ressources-cartes/) — CC BY 4.0.

The collection was created with AI assistance. No promotional links beyond appropriate attribution are required. See [LICENSE](LICENSE.md) and the license in each original ZIP.

## More free resources

- [Printable decks, PNG export and solitaire diagrams](https://reussite-carte.com/ressources-cartes/)
- [Original solitaire statistics and research](https://reussite-carte.com/statistiques/)
- [Free online solitaire games](https://reussite-carte.com/)

[Documentation en français](README.fr.md)
