"""Failing-first acceptance check for the alien-verdict entry.

The scorer reads /output/entry.txt: UTF-8, 1-250 chars, not only whitespace.
This check runs main.py with MAKEFUN_OUTPUT_DIR pointed at a scratch dir,
then inspects the exact file the scorer reads.
"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> int:
    failures = []
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        r = subprocess.run(
            [sys.executable, os.path.join(HERE, "main.py")],
            env=env, capture_output=True, text=True, timeout=30,
        )
        if r.returncode != 0:
            failures.append(f"main.py exited {r.returncode}: {r.stderr.strip()}")
            print("FAIL:", "; ".join(failures))
            return 1
        path = os.path.join(tmp, "entry.txt")
        if not os.path.isfile(path):
            failures.append("entry.txt was never written (print-to-stdout is not a file)")
        else:
            text = open(path, encoding="utf-8").read()
            n = len(text)
            if not (1 <= n <= 250):
                failures.append(f"entry.txt is {n} chars, must be 1-250")
            if not text.strip():
                failures.append("entry.txt is only whitespace")
            sentences = [s for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]
            if len(sentences) > 2:
                failures.append(f"entry has {len(sentences)} sentences, max 2")
            if "star" not in text.lower():
                failures.append("no one-star verdict in the text")
            print(f"entry.txt ({n} chars): {text!r}")
    if failures:
        print("FAIL:", "; ".join(failures))
        return 1
    print("PASS: output contract satisfied")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
