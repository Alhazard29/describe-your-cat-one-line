"""Describe Your Cat in One Line — make.fun entry.

Writes one line (at most 200 characters) describing the cat to
/output/entry.txt. Pure standard library, deterministic, no network.
"""

import os

LINE = (
    "Every morning at 5:12, Tono drops a dead gecko on my pillow, purring "
    "like a chef presenting a dish, and waits \u2014 my mother-in-law found "
    "the first one, and now she calls before visiting."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads outputs as another user: make the file world-readable.
    # (Never chmod the output directory itself, only files we create in it.)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
