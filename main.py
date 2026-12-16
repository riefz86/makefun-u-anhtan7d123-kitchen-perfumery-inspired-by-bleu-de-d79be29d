import os

ENTRY = """Blue-hour citrus woods, inspired by Bleu de Chanel — a 100 g home batch:
80 g perfumer's alcohol (or 190-proof vodka)
4 g grapefruit oil (FCF) · 3 g lemon oil (steam-distilled) · 0.5 g mint oil
1.5 g ginger oil · 5 g cedarwood oil · 4 g sandalwood oil · 2 g incense (frankincense) oil

1. Weigh the sandalwood, cedarwood and incense into a clean glass bottle; add ginger, then the citrus and mint last.
2. Pour in the alcohol, cap, and shake 30 seconds until clear.
3. Macerate 3 weeks in a dark cupboard, shaking daily for the first week; it opens bright, then settles into dry woods.
4. Optional: chill overnight, coffee-filter, and bottle in a dark spray vial.
Safety: patch-test one spray on your inner elbow, wait 24 hours before wearing, and keep citrus off sun-exposed skin."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
