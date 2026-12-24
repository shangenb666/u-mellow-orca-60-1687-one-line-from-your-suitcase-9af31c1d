"""One line spoken by a suitcase after the trip.

Entry length: 139 characters / 139 UTF-8 bytes (cap 160 characters).
Mechanism: paired counts (3 outfits/2 days, 14 magnets/7 days zipped)
and an already-completed transfer of sock ownership as the verdict.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "You packed 3 outfits for 2 days, forced in 14 magnets and one leaking "
    "snow globe, then left me zipped 7 days; the globe now owns the socks."
)
CAP = 160


def write_entry() -> Path:
    assert len(ENTRY) == 139, len(ENTRY)
    assert len(ENTRY.encode("utf-8")) == 139
    assert 1 <= len(ENTRY) <= CAP
    assert "\n" not in ENTRY  # one line, exactly as judged
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    written = []
    for name in ("entry.txt", "entry"):
        path = out_dir / name
        path.write_text(ENTRY, encoding="utf-8")
        try:
            path.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        except PermissionError:
            pass
        written.append(path)
    print(ENTRY)
    return written[0]


if __name__ == "__main__":
    write_entry()
