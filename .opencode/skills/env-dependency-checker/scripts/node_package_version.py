import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[4]
manifest_path = root / ".opencode" / "package.json"
installed_path = root / ".opencode" / "node_modules" / "@opencode-ai" / "plugin" / "package.json"

try:
    manifest = json.loads(manifest_path.read_text())
    expected = manifest["dependencies"]["@opencode-ai/plugin"]
except (OSError, KeyError, ValueError):
    print("@opencode-ai/plugin expected version not found in .opencode/package.json")
    sys.exit(1)

try:
    installed = json.loads(installed_path.read_text())["version"]
except (OSError, KeyError, ValueError):
    print("@opencode-ai/plugin is not installed")
    sys.exit(1)

expected = expected.lstrip("^~")
print(f"@opencode-ai/plugin installed={installed} expected={expected}")

if installed == expected:
    print("PASS")
    sys.exit(0)

print("FAIL version mismatch")
sys.exit(1)
