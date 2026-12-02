"""The midnight toast recipe contest — make.fun entry.

One recipe (1-600 characters) built on a single slice of bread plus at
most four pantry ingredients: salted butter, honey, chilli flakes and
cinnamon — a whole dessert hiding in a slice of toast.
"""

import os

ENTRY = (
    "MIDNIGHT TOAST: one thick slice of bread, salted butter, honey, chilli "
    "flakes, a pinch of cinnamon.\n"
    "Toast the slice dark and crisp at the edges. While it is still hot, "
    "spread generously with salted butter so it pools in the holes. Drizzle "
    "over a spoon of honey, shower with chilli flakes, and finish with the "
    "cinnamon.\n"
    "Eat standing at the counter at midnight, straight off the board: crisp, "
    "buttery, sweet heat, warm spice - a whole dessert hiding in a slice of "
    "toast, from four things already in the cupboard."
)
MAX_CHARS = 600


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry length {len(ENTRY)} out of range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")

    # Read-back verification: the file on disk must be byte-identical
    # to ENTRY and still inside the 1..MAX_CHARS gate.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "entry.txt differs from ENTRY"
    assert 1 <= len(written) <= MAX_CHARS, "written entry out of range"
    print("verified: entry.txt matches ENTRY exactly")


if __name__ == "__main__":
    main()
