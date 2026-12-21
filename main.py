import os
from pathlib import Path
import sys

TEXT = "80g perfumer's alcohol, 3g almond, 4g coffee, 2g tuberose, 2g jasmine sambac, 4g tonka bean, 2g cacao, 3g vanilla. Stir in a clean jar, cover; macerate 14 days dark, shaking daily. Patch-test 24h; stop if irritated. The alcohol is not an added note; it is only the carrier."


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = Path(output_dir())
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
