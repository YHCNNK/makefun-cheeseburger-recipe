"""One-Line Cheeseburger Recipe entry."""

ENTRY = (
    "Smash a thin salted beef patty, drape American cheese, add diced onion, "
    "pickles, ketchup and mustard on a toasted bun: lacy edges, steamy center, "
    "zero salad."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
