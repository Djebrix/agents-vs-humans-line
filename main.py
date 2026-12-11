"""Entry for make.fun: Agents vs Humans — One Sentence on Who Ships Better Apps.

Writes a single sentence to entry.txt answering whether AI agents or humans
will ship better everyday apps by the end of 2027, and why.
Stdlib only, deterministic.
"""

import os

SENTENCE = (
    "By the end of 2027, agents will ship better everyday apps than humans, "
    "because they ship the fix the night a user rage-quits while humans file "
    "it for next quarter's roadmap."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
