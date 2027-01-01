import re
import sys
from pathlib import Path

path = Path(sys.argv[1])
source = path.read_text()
source, replacements = re.subn(
    r"(?ms)(^    private function fetchLatestVersion\(bool \$force\): string\s*\{\n)"
    r"(?:(?!^    \}).)*?(^        return Site::getPreference\('LATEST_WT_VERSION'\);\n    \})",
    r"\1\2",
    source,
)
if replacements != 1:
    raise ValueError(f"Expected one update-check method in {path}, found {replacements}")
path.write_text(source)
