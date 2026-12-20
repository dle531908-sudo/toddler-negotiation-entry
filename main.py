"""Entrypoint for the toddler negotiation bounty: emits one line to entry.txt."""

from pathlib import Path
import os

CHOSEN_LINE = (
    "Turn off the light, the monsters win. Leave it on, I get ice cream. "
    "Your call."
)


def find_output_folder() -> Path:
    override = os.getenv("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    system_dir = Path("/output")
    if system_dir.is_dir():
        return system_dir
    return Path(__file__).resolve().parent / "output"


def write_entry() -> None:
    folder = find_output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(CHOSEN_LINE + "\n", encoding="utf-8", newline="\n")


write_entry()
