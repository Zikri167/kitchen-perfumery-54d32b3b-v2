"""Kitchen Perfumery challenger v3: write the recipe entry text."""

ENTRY = """Sweet Iris, original inspired-by La Vie Est Belle, not its formula: 140g total = 21g fragrance oils (15%) + 119g perfumer's alcohol. Minimum 2g per oil suits a 1g kitchen scale.
Tare a glass spray bottle on the scale; grams below are (amount, scale reading). Add in order: Base 9g: praline 3 (3), vanilla 2 (5), patchouli 2 (7), tonka bean 2 (9); Heart 7g: iris 3 (12), jasmine 2 (14), orange blossom 2 (16); Top 5g: blackcurrant 2 (18), pear 3 (21). Pause at each subtotal. Add alcohol slowly to scale 140; cap, roll gently.
Fresh pear-blackcurrant, powdery iris heart, warm praline-vanilla base. Label date; macerate 3-4 weeks in a dark cupboard, roll twice weekly, sniff weekly; rest 2 days, then spray.
Patch test first: dab inside wrist, wait 24 hours, wear only if skin stays calm."""


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    from pathlib import Path

    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
