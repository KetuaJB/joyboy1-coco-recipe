"""Write the perfume recipe to /output/entry.txt."""

import os

RECIPE = """Lychee-at-Dawn — 10 ml inspired-by spray (not the commercial formula)
You need: 10 ml spray bottle, pipette, 8 ml perfumer's alcohol (or 190-proof vodka), fragrance/essential oils.
1) In the bottle mix the base + heart: patchouli 8 drops, vetiver 3, vanilla 5, white musk 6; May rose 10, jasmine 8, lychee 6.
2) Add the alcohol, cap, roll 30 seconds, rest 24 h in a dark drawer.
3) My twist — citrus last, so it stays sparkling: bergamot (FCF) 12 drops + Sicilian/sweet orange 8. Roll again, rest 24 h more.
Blend ≈ 30% top / 36% heart / 34% base, about 20% scent oils. Shake gently; two sprays on pulse points open bright, dry down rosy-patchouli. Patch-test first, keep citrus skin out of strong sun."""


def main() -> None:
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
