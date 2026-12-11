"""Write the dying laptop's last line to /output/entry.txt.

The line is a deadpan joke in the style of Mitch Hedberg: it reads like
a plain battery report, then the second sentence reveals the laptop is
burning its last power on the announcement itself.
"""

import os

LINE = "I have 1% left. I am spending it telling you I have 1% left."

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def main():
    os.umask(0o022)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUT_FILE, 0o644)


if __name__ == "__main__":
    main()
