from pathlib import Path

ENTRY = "You poked elevator buttons with me, propped the laundry door, and dueled a pigeon at the bus stop, so the storm only signed my paperwork."


def load_entry() -> str:
    path = Path(__file__).with_name("entry.txt")
    if path.exists():
        return path.read_text(encoding="utf-8").strip()
    return ENTRY


def main() -> None:
    entry = load_entry()
    assert entry == ENTRY
    assert len(entry) <= 200
    assert entry.endswith(".")
    assert entry.count(".") == 1
    print(entry)


if __name__ == "__main__":
    main()
