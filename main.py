from pathlib import Path

EXCUSE = (
    "Your ice cream can melt; we locked ourselves inside after your 6:15 run "
    "to Ace Hardware for a $4.99 spare, so try that homewrecker."
)


def main() -> None:
    print(EXCUSE)
    payload = EXCUSE + "\n"
    for target in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            target.write_text(payload, encoding="utf-8")
            break
        except OSError:
            pass


if __name__ == "__main__":
    main()
