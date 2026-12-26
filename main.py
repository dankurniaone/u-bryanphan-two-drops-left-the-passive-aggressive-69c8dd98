import os

ENTRY = (
    "To whoever leaves two drops every Monday: thank you. "
    "I've started dating these sticky notes, and this one makes a lovely anniversary card."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
