"""Last Cookie Excuse: write the one-line entry to /output/entry.txt."""

ENTRY = "I changed my name to Santa in 2019. That cookie was addressed to me."


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
