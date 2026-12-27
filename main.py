import os

LINE = (
    "I'm away for New Year's Day and back Jan 2, so this auto-reply "
    "is the hardest-working version of me today — it has already "
    "replied faster than I managed all last year."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
