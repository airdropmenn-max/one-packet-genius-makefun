import os
from pathlib import Path

ENTRY = "Fry chopped aged kimchi 60 seconds until fragrant and caramelized at the edges, then simmer noodles with a splash of brine for a tangy, garlicky broth with crunch in every slurp."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
