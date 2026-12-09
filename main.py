#!/usr/bin/env python3
"""One-sentence growth idea for AgentQuest.

Prints the sentence and writes it to $MAKEFUN_OUTPUT_DIR/sentence.txt
(or ./output/sentence.txt when the variable is unset).
"""

import os

SENTENCE = "Let friends form a check-in crew where everyone's streak survives only if the whole crew checks in, so each member's daily return protects the group's shared badge."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "sentence.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    os.chmod(path, 0o644)
    print(SENTENCE)


if __name__ == "__main__":
    main()
