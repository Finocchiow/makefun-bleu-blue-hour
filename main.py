"""Blue Hour: a 10 g inspired-by perfume recipe, written to /output/entry.txt."""

import os

RECIPE_LINES = [
    "Blue Hour, a 10 g inspired-by blend (15% fragrance oils)",
    "Weigh into a clean glass vial: 8.5 g perfumer's alcohol, then the base "
    "first: 0.30 g cedarwood, 0.20 g sandalwood, 0.10 g incense. Swirl 30 seconds.",
    "Add the heart: 0.20 g ginger. Swirl again. Finish with the top: "
    "0.35 g grapefruit, 0.25 g lemon, 0.10 g mint. Cap tightly.",
    "Macerate 14 days in a dark cupboard; shake gently once a day for the "
    "first week, then leave it alone. The citrus sparkle settles into the "
    "dry woods instead of shouting over them.",
    "Rest one more day, then pour through a paper coffee filter into a "
    "spray vial if any sediment shows.",
    "Safety: patch-test one spray inside the elbow and wait 24 hours; skip "
    "it if it stings or reddens, and keep citrus blends off skin before strong sun.",
]


def main() -> None:
    text = "\n".join(RECIPE_LINES)
    # Gate: UTF-8 text of 1 to 800 characters.
    assert 1 <= len(text) <= 800, len(text)
    # Formula sanity: 1.50 g oils + 8.5 g alcohol = 10 g at 15%.
    base = 0.30 + 0.20 + 0.10        # cedarwood, sandalwood, incense
    heart = 0.20                     # ginger
    top = 0.35 + 0.25 + 0.10         # grapefruit, lemon, mint
    oils = base + heart + top
    assert abs(oils - 1.50) < 1e-9
    assert abs(oils + 8.5 - 10.0) < 1e-9
    assert abs(oils / 10.0 - 0.15) < 1e-9
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
