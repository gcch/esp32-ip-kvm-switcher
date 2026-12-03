Import("env")

from pathlib import Path
import re
from datetime import datetime, timezone

project_dir = Path(env.subst("$PROJECT_DIR"))
changelog = (project_dir / "CHANGELOG.md").read_text(encoding="utf-8")
match = re.search(
    r"(?m)^##\s+\[?v?(\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?)\]?(?:\s+-\s+.*)?\s*$",
    changelog,
)
if not match:
    raise RuntimeError("CHANGELOG.md must start with a version heading such as ## v1.3.0")

version = match.group(1)
build_number = datetime.now(timezone.utc).strftime("%y%m%d-%H%M%S")
env.Append(CPPDEFINES=[
    ("FIRMWARE_VERSION", '\\"' + version + '\\"'),
    ("BUILD_NUMBER", '\\"' + build_number + '\\"'),
])
