import os

LINE = (
    "I'm away for New Year's Day, so this auto-reply is the "
    "hardest-working version of me available today — the original "
    "returns, reluctantly, on Jan 2."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
