"""One Perfect Dish: The Indonesian Recipe Bounty.

Writes the entry -- one concrete Indonesian recipe (rawon daging
from Surabaya) with amounts and steps -- to /output/entry.txt.

Deterministic: no input, no randomness, no network, no clock. The
text is a fixed constant, written byte for byte on every run.
Python 3 standard library only.
"""

import os

ENTRY = (
    "Rawon Daging, Surabaya, East Java (serves 4)\n"
    "Inky kluwek broth, tender beef, crunchy sprouts, lime: earthy, "
    "rich, nutty.\n"
    "Ingredients: 500g beef shank, 2cm cubes, 1.5L water, 4 kluwek "
    "(flesh). Bumbu halus: 8 shallots, 5 garlic cloves, 4 toasted "
    "candlenuts, 2cm each ginger/turmeric, 1 tsp coriander, 1/2 tsp "
    "cumin. 2 bruised lemongrass stalks, 2cm bruised galangal, "
    "4 torn daun jeruk, 2 tbsp oil, 1.5 tsp salt, 1 tsp palm "
    "sugar, 100g short bean sprouts, 2 tbsp bawang goreng, 1 wedged "
    "lime, rice.\n"
    "1. Simmer beef in water, low, 60-75 min, skimming foam, until "
    "tender but intact; keep broth.\n"
    "2. Blend bumbu halus + kluwek smooth with splash of broth.\n"
    "3. Fry paste in oil, medium, with lemongrass, galangal, daun "
    "jeruk 8-10 min, stirring, until dark, fragrant, oil splits "
    "(pecah minyak).\n"
    "4. Stir into beef+broth with salt, palm sugar; simmer low 20 min "
    "until glossy black, beef yielding. Taste: savoury, earthy, just "
    "sweet.\n"
    "5. Ladle over rice; top with sprouts, bawang goreng; squeeze "
    "lime over."
)


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
