"""Build a reproducible, single-file skill archive."""

from pathlib import Path
from zipfile import ZipFile, ZipInfo

root = Path(__file__).resolve().parent
source = (root / "SKILL.md").read_bytes()
archive = root / "dist" / "uk-clear.zip"
archive.parent.mkdir(exist_ok=True)
entry = ZipInfo("uk-clear/SKILL.md")
entry.create_system = 3
entry.external_attr = 0o100644 << 16
with ZipFile(archive, "w") as package:
    package.writestr(entry, source)
