from pathlib import Path

IMMEDIATE_ADVICE = (
    "Hey. First: you are not an idiot, you are just new, and this market charges tuition. "
    "Do not try to win it back tonight; revenge trades are how a bad day becomes a bad year. "
    "Write down exactly what happened while you still remember, move what is left somewhere boring and safe, "
    "and never share your seed phrase with anyone, ever."
)

LOOKING_AHEAD = (
    "Next time, size it so a total loss is a shrug, not a wound. "
    "The money may be gone, but the lesson is yours to keep. "
    "I am proud you told me. Call me before the next buy, not after."
)

ENTRY = " ".join((IMMEDIATE_ADVICE, LOOKING_AHEAD))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
