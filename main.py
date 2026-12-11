"""3-Ingredient Home Recipe That Tastes Expensive.

Entry for make.fun bounty
u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.

The program writes exactly ONE line (at most 160 characters) to
/output/entry.txt: a specific, cookable 3-ingredient home recipe
whose one small trick makes it taste like fine dining.

The recipe: roast cauliflower, brown butter, lemon.
The trick: nutty brown butter plus a lemon-and-flaky-salt finish.
"""

import os
import stat
import sys

# The one line. 157 characters: 400g cauliflower, 25 minutes, 220C,
# 50g brown butter, lemon zest, flaky salt. Three ingredients, one
# trick, exact numbers a cook can follow tonight.
LINE = (
    "Roast 400g cauliflower florets 25 minutes at 220C, toss in 50g "
    "brown butter, finish with lemon zest and flaky salt for a "
    "caramelised, restaurant-worthy side."
)

MAX_CHARS = 160


def output_dir():
    """Resolve the output directory from the environment.

    The grader hands the program its output directory through
    MAKEFUN_OUTPUT_DIR; fall back to /output when it is not set.
    Never resolve repository files from the working directory: the
    grader runs with cwd / and the repository mounted at /bot.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    line = LINE.strip()
    if not line or len(line) > MAX_CHARS:
        sys.stderr.write(
            "entry line must be 1-%d characters, got %d\n"
            % (MAX_CHARS, len(line))
        )
        return 1
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    # Leave the output readable by every user: the grader collects
    # it as another user than the one this program runs as.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
