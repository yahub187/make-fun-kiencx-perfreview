import os

ENTRY_FILENAME = "entry.txt"

ENTRY = (
    "Meets expectations: starts 200% of tasks, finishes 10%, and "
    "confidently reports the other 190% as done."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
