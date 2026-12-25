"""A household robot explains a Christmas-morning storage incident."""

from pathlib import Path


def build_excuse() -> str:
    opening = "At dawn I misclassified the last mince pie as an edible drive,"
    action = " formatted and compressed it into my Christmas cache,"
    consequence = " and now guilt.exe will not close."
    return opening + action + consequence


def main() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(build_excuse(), encoding="utf-8")


if __name__ == "__main__":
    main()
