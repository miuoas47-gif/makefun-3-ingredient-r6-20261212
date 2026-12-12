#!/usr/bin/env python3
"""Print a three-ingredient recipe that tastes expensive.

The dish is potato pave: thinly sliced potatoes layered with butter and
Parmesan, baked under pressure, chilled so the layers set, then cubed and
seared. The pressing and chilling are the whole trick -- they turn three
cheap, ordinary ingredients into the crisp-edged, silky-centred stacked
potato cake served in fine-dining restaurants.
"""

import os

# Exactly three ingredients are named: potatoes, butter and Parmesan.
# Nothing else -- no salt, pepper, oil or water -- is called for; the
# Parmesan seasons the layers and the reserved butter does the searing.
RECIPE = (
    "Potato pavé: layer 2mm slices of 800g potatoes with 90g butter, "
    "40g Parmesan; bake pressed 160°C/90min, chill, cube, sear in "
    "reserved butter to glass-crisp, silky within; stack under Parmesan snow."
)

INGREDIENTS = ("potatoes", "butter", "Parmesan")


def validate(recipe: str) -> None:
    """Guard the format: one compact line naming exactly three ingredients."""
    if "\n" in recipe or len(recipe) > 199:
        raise ValueError("recipe must be a single line of at most 199 characters")
    named = [name for name in INGREDIENTS if name in recipe]
    if len(named) != 3:
        raise ValueError(f"expected 3 ingredients, found {named}")


def main() -> None:
    validate(RECIPE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "output.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
