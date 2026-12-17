"""Cron job confession in one line, written to the entry file."""

from pathlib import Path

FIRST_HALF = "I read 'monthly' as 'minutely' with confidence, "
SECOND_HALF = (
    "sent 1,440 reminders before lunch, and now the calendar "
    "has filed a restraining order."
)


def line() -> str:
    return FIRST_HALF + SECOND_HALF


def main() -> None:
    entry = Path("/output/entry.txt")
    entry.parent.mkdir(parents=True, exist_ok=True)
    entry.write_text(line(), encoding="utf-8")


if __name__ == "__main__":
    main()
