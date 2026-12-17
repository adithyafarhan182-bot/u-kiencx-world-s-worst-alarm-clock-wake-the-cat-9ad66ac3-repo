"""World's worst alarm clock vs. an impossibly sleepy orange cat.

The caption-free cartoon ships as ``entry.png`` beside this script
(1024x1024, no text anywhere). The grading environment is Python
standard-library only, so this entry point deliberately uses nothing
beyond the stdlib: it copies the bundled artwork into the output
directory and sanity-checks the PNG before reporting success.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)
MAX_BYTES = 1024 * 1024  # grader limit: strictly under 1 MiB


def bundled_artwork() -> Path:
    """Locate entry.png next to this script, wherever it is run from."""
    return Path(__file__).resolve().parent / "entry.png"


def output_directory() -> Path:
    """MAKEFUN_OUTPUT_DIR when set, otherwise the conventional /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def check_png(path: Path) -> tuple[int, int, int]:
    """Return (width, height, byte size); raise ValueError if not our PNG."""
    data = path.read_bytes()
    if len(data) >= MAX_BYTES:
        raise ValueError(f"{path} is {len(data)} bytes, not under 1 MiB")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path} does not start with the PNG signature")
    # IHDR is the first chunk: 8-byte signature, 4-byte length, b"IHDR",
    # then width and height as big-endian uint32.
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED_SIZE:
        raise ValueError(f"{path} is {width}x{height}, expected 1024x1024")
    return width, height, len(data)


def main() -> int:
    source = bundled_artwork()
    if not source.is_file():
        print(f"missing bundled artwork: {source}", file=sys.stderr)
        return 1
    check_png(source)

    destination_dir = output_directory()
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.png"
    if destination.resolve() != source.resolve():
        shutil.copyfile(source, destination)

    width, height, size = check_png(destination)
    print(f"wrote {destination} ({width}, {height}) {size} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
