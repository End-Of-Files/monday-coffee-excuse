from pathlib import Path

EXCUSE = "I'm not slow—the beans are having a crisis of purpose after seeing your Monday calendar."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
