#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one short DIY recipe that recreates the Baccarat Rouge 540 scent at
home from its public notes (saffron and jasmine on top; amberwood and
ambergris in the heart; fir balsam, cedar, sugar cane, ambroxan and oakmoss
in the base) to /output/entry.txt (gate: 1-1000 UTF-8 characters, not only
whitespace). Deterministic: the same recipe on every run.
"""

import os

RECIPE = (
    "DIY Baccarat Rouge 540-style parfum (inspired-by, not the commercial "
    "formula). You need saffron threads, jasmine absolute, amberwood oil, "
    "ambergris tincture, fir balsam, cedarwood oil, sugar-cane absolute, "
    "ambroxan (10% dilution) and oakmoss absolute, plus perfumer's alcohol, "
    "all from a DIY fragrance supplier. Concentrate: steep 6 saffron threads "
    "and 5 drops jasmine absolute (top) in 8 ml alcohol for 24 hours, then "
    "add 6 drops amberwood and 4 drops ambergris tincture (heart), followed "
    "by 5 drops fir balsam, 5 drops cedarwood, 4 drops sugar-cane absolute, "
    "6 drops ambroxan and 3 drops oakmoss (base). Top up to 10 ml with "
    "alcohol and swirl gently. Macerate 4 weeks in a cool dark place, "
    "shaking every few days. Dilute: mix 1 part concentrate with 1 part "
    "alcohol for an eau de parfum (about 10% fragrance), then rest 48 hours "
    "so the notes settle. Apply 1-2 sprays to pulse points; patch-test a "
    "drop on your inner arm first and wait 24 hours. Store upright, sealed, "
    "away from heat and light."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = RECIPE
    content = text + "\n"
    encoded = content.encode("utf-8")
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(encoded) <= 1000, (
        f"entry must be 1-1000 UTF-8 chars, got {len(encoded)}"
    )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(content)
    print(text)


if __name__ == "__main__":
    main()
