"""Good Girl, Inspired: A Kitchen Perfumery Recipe entry for make.fun.

A 30 gram home perfumery recipe at 20 percent fragrance oils,
inspired by the floral-gourmand profile of tuberose, jasmine
sambac, almond, tonka bean, coffee, cacao and vanilla. The frozen
recipe text below is final: the gram weights sum to 6.0 grams of
oils in 24.0 grams of perfumer's alcohol, the mixing order keeps
the bright floral heart on top, and the maceration, curing and
patch-test steps are part of the entry, not decoration.

Running this file writes the recipe verbatim to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output) for the bounty harness.
"""

import os

ENTRY = "Good Girl, Inspired (30g, 20% oils) — for Nadia, whose sister stole her last good bottle before payday; this batch is hers to keep.\nUse perfume-grade fragrance oils only, never kitchen extracts. Weigh: tuberose 1.5g, jasmine sambac 1.2g, almond 0.7g, tonka bean 0.7g, coffee 0.8g, cacao 0.6g, vanilla 0.5g (oils 6.0g), perfumer's alcohol 24.0g.\n1) In a clean glass bottle, stir almond, tonka and vanilla into half the alcohol until clear. 2) Add coffee and cacao; swirl 1 minute. 3) Add tuberose and jasmine sambac last so the bright floral heart stays on top, then the rest of the alcohol. 4) Cap, shake 30 seconds.\nMacerate 14 days in a dark cupboard, shaking daily; cure 7 more days untouched. If florals drown, next batch move 0.2g from vanilla to tuberose.\nPatch-test one drop inside the elbow, wait 24 hours; redness means do not wear it. Spray fabric first, never broken skin."
DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_dir() -> str:
    """Output directory from the environment, empty meaning default."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def write_entry() -> str:
    """Write the frozen recipe verbatim and return the path used."""
    out = resolve_output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    # Binary write keeps the em dash and line breaks byte-identical
    # to the tournament winner on every platform.
    with open(path, "wb") as f:
        f.write(ENTRY.encode("utf-8"))
    return path


def main() -> None:
    """Validate the recipe shape, then write it for the harness."""
    assert ENTRY.count("\n") == 4, "recipe keeps its five frozen lines"
    write_entry()


if __name__ == "__main__":
    main()
