import os

LINE = (
    "You stock kale for the person you pretend to be and pudding "
    "for 2 AM you; I have to keep both liars cold."
)


def main():
    assert 1 <= len(LINE) <= 139
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
