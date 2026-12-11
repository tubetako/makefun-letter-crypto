import os
from pathlib import Path

MAX_CHARS = 700

ENTRY = """Hey,

I know that sick, quiet feeling after clicking send — I have stared at a wallet balance like it might apologize and come back. It won't, and that does not make you foolish; it makes you new at something designed to punish rushing.

Here is the lesson I kept: slow is a feature. Check the address, the network, and the amount out loud, and send a tiny test first whenever you can. Boring steps are how people stay in this game.

You paid tuition, not a verdict. Rest, write down what happened while it is fresh, and come back steadier. I am still in your corner."""


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    default = Path("/output")
    if default.is_dir() and os.access(default, os.W_OK):
        return default
    return Path("./output")


def main() -> None:
    entry = ENTRY
    assert len(entry) <= MAX_CHARS
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(entry, encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
