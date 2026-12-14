"""Alarm clock excuse entry for make.fun.

Writes one funny line, in the alarm clock's own voice, to the
grader output directory. Output-first: the primary write goes to
MAKEFUN_OUTPUT_DIR (or /output); any local copy is best-effort.
"""

import os

SETUP = "My cord is frayed, so every ring became a tiny electric kiss"
TWIST = "the last thing I told the outlet before it went dark was 'he's on his own, chief.'"


def compose_line():
    line = SETUP + "; " + TWIST
    if not 1 <= len(line) <= 200:
        raise ValueError("entry line outside the 1-200 character gate")
    return line


LINE = compose_line()


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    return path


def main():
    write_entry()
    try:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
