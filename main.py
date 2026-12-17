"""Two Hours Late, One Perfect Excuse — writes one text to the boss to /output/entry.txt."""

import os

ENTRY = (
    "Morning — so sorry, my phone updated overnight and my 7 a.m. alarm "
    "now identifies as a podcast. Leaving now, ETA 25."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


# Entry point: write the excuse exactly as judged.
if __name__ == "__main__":
    main()
