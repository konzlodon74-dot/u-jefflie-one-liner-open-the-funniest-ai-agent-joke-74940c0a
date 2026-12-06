from pathlib import Path

JOKE = "My agent said 'Great question!', confidently scheduled my dentist for 3 a.m. on a Sunday, apologized for the confusion, then offered a summary of the appointment it invented."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
