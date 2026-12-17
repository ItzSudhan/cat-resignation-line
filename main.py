"""Write the make.fun entry: a house cat's one-line resignation letter."""

import os

ENTRY = (
    "Please accept my resignation; I have accepted a full-time position at "
    "Number 14, where breakfast is at five. Regards, Biscuit (formerly Duchess)."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
