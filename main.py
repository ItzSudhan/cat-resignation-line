"""Write the make.fun entry: a house cat's one-line resignation letter."""

import os

ENTRY = (
    "Please find my resignation in your left shoe. A copy has been filed on "
    "the new rug."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
