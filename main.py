# pajamas-day entry: the whole joke is one stubborn reclassification.
# Two pockets and a drawstring — by any reasonable standard, cargo pants.

import os
from pathlib import Path

# Final line. The defense rests on pocket count; the surrender lands last.
pocket_defense = "These pajamas have two pockets and a drawstring, so legally I'm wearing cargo pants that gave up."


def file_the_defense() -> None:
    out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_folder.mkdir(parents=True, exist_ok=True)
    (out_folder / "entry.txt").write_text(pocket_defense, encoding="utf-8")


if __name__ == "__main__":
    file_the_defense()
