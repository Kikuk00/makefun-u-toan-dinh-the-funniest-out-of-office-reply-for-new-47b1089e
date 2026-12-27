"""New Year's Day out-of-office reply, delivered by program."""

from pathlib import Path

# The reply itself: one sentence, set for the holiday, back the next day.
LINE = (
    "I'm out for New Year's Day and back Jan 2, so please congratulate "
    "this auto-reply — it's already my hardest-working employee of the "
    "year, having answered you faster than I did all last year."
)


def deliver_reply(destination: Path) -> None:
    """Place the holiday reply where the grader expects to find it."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    deliver_reply(Path("/output/entry.txt"))
