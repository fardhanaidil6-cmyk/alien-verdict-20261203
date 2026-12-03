"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of Earth, filed by a disappointed
alien tourist, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

LINE = (
    "Tuesday I queued 40 minutes at a drive-thru for a burger smaller "
    "than my shuttle's ashtray. "
    "One star - they call this 'fast food' and mean it as praise."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
