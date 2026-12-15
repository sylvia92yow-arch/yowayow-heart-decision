"""Build the portable plugin archive from an explicit file list."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

root = Path(__file__).resolve().parent
plugin = root / "plugins/yowayow"
with ZipFile(root / "yowayow.zip", "w") as archive:
    for name in ("plugin.json", "mcp.json", "skills/yowayow/SKILL.md", "LICENSE"):
        source = root if name == "LICENSE" else plugin
        archive.writestr(ZipInfo(name), (source / name).read_bytes(), ZIP_DEFLATED)
