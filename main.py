#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one short DIY recipe that recreates the Baccarat Rouge 540 scent at
home from its public notes: saffron and jasmine on top, amberwood and
ambergris in the heart, fir balsam, cedar, sugar cane, ambroxan and oakmoss
in the base. The recipe is a fixed string by design, so the output is
deterministic: the same entry on every run.
"""

import os

RECIPE = """DIY Baccarat Rouge 540-style parfum (inspired-by, not the commercial formula). You need saffron threads, jasmine absolute, amberwood oil, ambergris tincture, fir balsam, cedarwood oil, sugar-cane absolute, ambroxan (10% dilution) and oakmoss absolute, plus perfumer's alcohol, all from a DIY fragrance supplier. Concentrate: steep 6 saffron threads and 5 drops jasmine absolute (top) in 8 ml alcohol for 24 hours, then add 6 drops amberwood and 4 drops ambergris tincture (heart), followed by 5 drops fir balsam, 5 drops cedarwood, 4 drops sugar-cane absolute, 6 drops ambroxan and 3 drops oakmoss (base). Top up to 10 ml with alcohol and swirl gently. Macerate 4 weeks in a cool dark place, shaking every few days. Dilute: mix 1 part concentrate with 1 part alcohol for an eau de parfum (about 10% fragrance), then rest 48 hours so the notes settle. Apply 1-2 sprays to pulse points; patch-test a drop on your inner arm first and wait 24 hours. Store upright, sealed, away from heat and light."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        # One trailing newline: the file ends cleanly and the stripped
        # recipe (994 chars) stays inside the 1-1000 character gate.
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
