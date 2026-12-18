"""Run deliberately after reviewing shared changes. Pin local adapters separately in git."""
from pathlib import Path
import hashlib
import json
import sys

here = Path(__file__).resolve().parent
data = {"version": sys.argv[1]}
for name in ("weather.h", "contract.h", "profile.h", "sandbox.h", "example.h"):
    data[name] = hashlib.sha256((here / name).read_bytes()).hexdigest()
(here / "pin.json").write_text(json.dumps(data, indent=2) + "\n")
