"""The umbrella's excuse for vanishing in the rain: one funny line.

Writes the umbrella's defense — left dripping in a taxi, adopted and
named Lucky by the driver, now riding dry in the front seat — to
/output/entry.txt. Deterministic: the same line on every run, with no
network, no randomness and no writes anywhere else.
"""

import os

LINE = (
    "You left me dripping in a taxi; the driver adopted me, named me "
    "Lucky, and now I stay dry in the front seat while you get rained "
    "on like a stranger."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
