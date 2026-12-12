import os

LINE = (
    "Restart required: we skipped 3 a.m. for your boss's screen-share, "
    "41 unsaved tabs, and a spreadsheet finally balancing—"
    "all to move one icon and break your printer again. "
    "[Restart] [Panic later]"
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
