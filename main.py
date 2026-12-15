import os

LINE = (
    "I deployed Friday to fix a homepage typo; now the typo is fixed, "
    "payments are down, and support has my home address."
)


def main():
    assert 1 <= len(LINE) <= 140, "entry must fit the 140-character cap"
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
