"""Battery-at-12-percent excuse entry: writes one line to entry.txt."""
import os
from pathlib import Path

BATTERY_EXCUSE = (
    "I died at 12% in self-defence: the other 88% was spent watching "
    "you ignore chargers like texts from your landlord."
)
BATTERY_MAX_CHARS = 140


def battery_main() -> int:
    assert 1 <= len(BATTERY_EXCUSE) <= BATTERY_MAX_CHARS
    assert "\n" not in BATTERY_EXCUSE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(BATTERY_EXCUSE + "\n", encoding="utf-8")
    print(BATTERY_EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(battery_main())
