"""Run from either checkout. Optionally compare a second checkout."""
import argparse
from pathlib import Path
import hashlib
import json
import subprocess
import tempfile

here = Path(__file__).resolve().parent
root = here.parents[1]
files = ("weather.h", "contract.h")
parser = argparse.ArgumentParser()
parser.add_argument("--peer", type=Path)
args = parser.parse_args()


def verify(folder):
    pin = json.loads((folder / "pin.json").read_text())
    for name in files:
        if hashlib.sha256((folder / name).read_bytes()).hexdigest() != pin[name]:
            raise SystemExit(f"{folder / name} differs from pin.json")
    return pin


pin = verify(here)
if args.peer:
    peer = args.peer.resolve() / "tools/atlas-core"
    if verify(peer) != pin:
        raise SystemExit("Shared versions differ")
    subprocess.run(["python3", str(peer / "verify.py")], check=True)

cmd = ["cc", "-std=c11", "-Wall", "-Wextra", "-Werror", "-O2"]
if (root / "include/atlas_plan.h").exists():
    cmd.extend(["-Itests/atlas/mocks", "src/atlas_climate.c"])
else:
    for key, name in (("SUN", "LittlerootTown"), ("FOG", "CaveOfOrigin_B1F")):
        data = json.loads((root / "data/maps" / name / "map.json").read_text())
        cmd.append(f"-DMAP_{key}={data['weather']}")
with tempfile.TemporaryDirectory() as tmp:
    exe = Path(tmp) / "check"
    subprocess.run(cmd + ["-Iinclude", here / "check.c", "-o", exe], cwd=root, check=True)
    subprocess.run([exe], check=True)
print(root.name, pin["version"], "weather contracts passed")
