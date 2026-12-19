"""Kitchen Perfumery entry: a beginner DIY perfume recipe.

Writes one text (<= 1000 characters) to /output/entry.txt.
Set MAKEFUN_OUTPUT_DIR to override the output directory for local tests.
"""

import os
from pathlib import Path

ENTRY = """Black Coffee & Vanilla Perfume (30.00 g, ~30 ml)
Black Opium-inspired notes: black coffee, vanilla, jasmine, orange blossom, pear, pink pepper, patchouli, cedar.

Weigh (0.1 g scale; 10% = diluted in perfumer's alcohol):
Perfumer's alcohol 21.40 g
Vanilla absolute 10% 3.00 g
Coffee CO2 extract 10% 2.40 g
Jasmine absolute 10% 0.80 g
Orange blossom absolute 10% 0.70 g
Pear accord 0.60 g
Patchouli essential oil 10% 0.40 g
Cedarwood essential oil 10% 0.40 g
Pink pepper essential oil 10% 0.30 g
Total: 30.00 g

Method: In a clean glass bottle, add base first (vanilla, coffee, patchouli, cedar), then heart (jasmine, orange blossom), then top (pear, pink pepper). Add alcohol, cap, shake 1 minute. Macerate 2-4 weeks cool and dark, shaking daily in week 1. Filter through a coffee filter if cloudy; bottle as a spray.

Safety: Patch-test inside the elbow; wait 24-48 hours before wearing. Keep away from flame and heat. Not for broken skin or children. Stop if irritation occurs."""


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= 1000, f"entry text is {len(text)} chars, limit is 1000"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
