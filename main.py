#!/usr/bin/env python3
"""Midnight Hot-Honey Toast — make.fun entry.

Writes one toast recipe (concept A) to entry.txt in the output directory
given as argv[1], or /output by default. Stdlib only.

The recipe is 1 thick slice of white bread plus exactly three ordinary
pantry ingredients (salted butter, honey, chilli flakes), made with a
toaster only — no oven, no grill, no extra ingredients.
"""

import os
import sys

RECIPE = (
    "Midnight Hot-Honey Toast\n"
    "Toast 1 thick slice of white bread until deep golden and crisp at the "
    "edges. Spread with 1 tbsp salted butter so it melts into every crumb. "
    "Drizzle 1 tsp honey in slow ribbons, then scatter a pinch of chilli "
    "flakes over the top. Sweet, salty, gentle heat — the crunch gives way "
    "to buttery, sticky comfort, and the honey catches the light like "
    "amber. Eat it standing up, over the sink, before it cools."
)


def main() -> None:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)

    # Gate: 1-600 characters, not whitespace-only.
    if not (1 <= len(RECIPE) <= 600):
        raise SystemExit(f"recipe length {len(RECIPE)} out of range 1-600")
    if not RECIPE.strip():
        raise SystemExit("recipe is whitespace-only")

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    # World-readable: mode 0600 made the server grader fail once before.
    os.chmod(path, 0o644)

    # Verify what was actually written: content, length, and file mode.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != RECIPE:
        raise SystemExit("entry.txt content does not match recipe")
    if oct(os.stat(path).st_mode & 0o777) != "0o644":
        raise SystemExit("entry.txt is not mode 0644")
    print(f"wrote {path}: {len(written)} characters")


if __name__ == "__main__":
    main()
