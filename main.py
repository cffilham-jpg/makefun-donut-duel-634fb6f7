"""Write the donut duel recipe in the make.fun output format."""

import os
import tempfile
from pathlib import Path


ENTRY = """Brown-Butter Vanilla Donuts (makes 12)
Dough: 500g bread flour, 60g sugar, 7g instant yeast, 5g salt, 240ml milk at 40C, 2 eggs, 60g butter browned then cooled, 1 tsp vanilla.
1. Whisk flour, sugar, yeast and salt. Add milk, eggs, brown butter and vanilla; knead 8 minutes until smooth and elastic. Cover and rise 60 minutes, until doubled.
2. Roll to 1.5cm thick on a floured bench. Cut 8cm rings with 3cm holes, place on a floured tray, cover and rest 30 minutes until puffy.
3. Heat 5cm neutral oil to 175C. Fry 2-3 at a time, 60-75 seconds per side, until deep golden. Drain on a rack 2 minutes.
Glaze: whisk 200g icing sugar, 3 tbsp milk, 1 tsp vanilla and a pinch of salt until pourable. Dip warm donuts, let glaze set 10 minutes. Best eaten the same day."""


def write_entry() -> Path:
    if not ENTRY.strip() or len(ENTRY) > 1000:
        raise ValueError("Entry must contain 1 to 1000 non-blank characters.")

    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured is not None:
        directory = Path(configured)
        directory.mkdir(parents=True, exist_ok=True)
        destination = directory / "entry.txt"
        destination.write_bytes(ENTRY.encode("utf-8"))
        return destination

    for directory in (Path("/output"), Path("out")):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            destination = directory / "entry.txt"
            destination.write_bytes(ENTRY.encode("utf-8"))
            return destination
        except OSError:
            continue

    destination = Path(tempfile.mkdtemp()) / "entry.txt"
    destination.write_bytes(ENTRY.encode("utf-8"))
    return destination


if __name__ == "__main__":
    print(write_entry())
