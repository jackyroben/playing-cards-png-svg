"""Render the seven original SVG packs as PNG at 2x resolution."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from io import BytesIO
import json
import cairosvg
from PIL import Image

root = Path(__file__).resolve().parents[1]
out = root / "png"
out.mkdir(exist_ok=True)
total = 0
for src in sorted((root / "decks").glob("*-playing-cards-svg.zip")):
    slug = src.name.removesuffix("-svg.zip")
    dest = out / (slug + "-png.zip")
    with ZipFile(src) as original, ZipFile(dest, "w", ZIP_DEFLATED) as target:
        atlas = json.loads(original.read("atlas.json"))
        cards = atlas["cards"]
        assert len(cards) == 59, (src, len(cards))
        for card in cards:
            name = card["file"]
            data = cairosvg.svg2png(bytestring=original.read(name), output_width=card["w"]*2, output_height=card["h"]*2)
            with Image.open(BytesIO(data)) as img:
                assert img.size == (card["w"]*2,card["h"]*2)
                img.verify()
            target.writestr(Path(name).with_suffix(".png").name, data)
            card["file"] = Path(name).with_suffix(".png").name
            for key in ("x", "y", "w", "h"):
                card[key] *= 2
        for key in ("width", "height"):
            atlas[key] *= 2
        atlas["format"] = "PNG"
        atlas["scale"] = 2
        data = cairosvg.svg2png(bytestring=original.read("spritesheet.svg"), scale=2)
        with Image.open(BytesIO(data)) as img:
            sw, sh = img.size
            img.verify()
        assert all(c["x"]+c["w"] <= sw and c["y"]+c["h"] <= sh for c in cards)
        target.writestr("spritesheet.png", data)
        target.writestr("atlas.json", json.dumps(atlas, indent=2))
        target.writestr("LICENSE.txt", original.read("LICENSE.txt"))
        target.writestr("CHANGES.txt", "Rendered original SVG graphics to PNG at 2x resolution using CairoSVG. Original attribution and license are retained.\n")
        total += len(cards)
    with ZipFile(dest) as check:
        assert check.testzip() is None
        assert len([n for n in check.namelist() if n.endswith(".png")]) == 60
    print(f"{dest.name}: 59 cards + spritesheet; {dest.stat().st_size} bytes")
assert total == 413, total
print(f"Verified {total} individual PNG graphics.")
