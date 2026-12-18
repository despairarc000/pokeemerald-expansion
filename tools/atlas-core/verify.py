"""Run from either checkout. Optionally compare a second checkout."""
import argparse
from pathlib import Path
import hashlib
import json
import subprocess
import tempfile
import sys

here = Path(__file__).resolve().parent
root = here.parents[1]
files = ("weather.h", "contract.h", "profile.h", "sandbox.h", "example.h")
parser = argparse.ArgumentParser()
parser.add_argument("--peer", type=Path)
args = parser.parse_args()


def verify(folder):
    pin = json.loads((folder / "pin.json").read_text())
    if set(pin) != set(files) | {"version"}:
        raise SystemExit("Invalid portable file list")
    for name in files:
        if hashlib.sha256((folder / name).read_bytes()).hexdigest() != pin[name]:
            raise SystemExit(f"{folder / name} differs from pin.json")
    return pin


pin = verify(here)
subprocess.run([sys.executable, "-B", str(here / "catalog.py")] +
               (["--peer", str(args.peer)] if args.peer else []), check=True)
subprocess.run([sys.executable, "-B", str(here / "test_catalog.py")], check=True)
if args.peer:
    peer = args.peer.resolve() / "tools/atlas-core"
    if verify(peer) != pin:
        raise SystemExit("Shared versions differ")
    subprocess.run(["python3", str(peer / "verify.py")], check=True)

cmd = ["cc", "-std=c11", "-Wall", "-Wextra", "-Werror", "-O2"]
if (root / "include/atlas_plan.h").exists():
    cmd.extend(["-Itests/atlas/mocks", "-ffunction-sections", "-Wl,--gc-sections"])
    modules = "climate weather state habitat plan terrain water stream ocean mountain tiles tiles_data"
    cmd.extend(f"src/atlas_{name}.c" for name in modules.split())
else:
    for key, name in (("SUN", "LittlerootTown"), ("FOG", "CaveOfOrigin_B1F")):
        data = json.loads((root / "data/maps" / name / "map.json").read_text())
        cmd.append(f"-DMAP_{key}={data['weather']}")
    import struct
    tiles = (root / "data/layouts/LittlerootTown/map.bin").read_bytes()
    tile = next(t for (t,) in struct.iter_unpack("<H", tiles) if not t & 0x0c00)
    cmd.append(f"-DMAP_TILE={tile}")
with tempfile.TemporaryDirectory() as tmp:
    exe = Path(tmp) / "check"
    modules = ["WORLD", "CREATURE", "LIFE", "REGION"]
    for count in range(5):
        flags = ["-DATLAS_" + name + "=1" for name in modules[:count]]
        harness = '#include "sandbox.h"\nint main(void) { return 0; }\n'
        subprocess.run(["cc", "-Wall", "-Werror", "-std=c11", "-x", "c", "-I", here,
                        *flags, "-", "-o", exe], input=harness, text=True, check=True)
        subprocess.run([exe], check=True)
    for name in modules[1:]:
        bad = subprocess.run(["cc", "-fsyntax-only", "-x", "c", "-DATLAS_"+name+"=1",
                              here / "sandbox.h"], capture_output=True)
        if not bad.returncode or b"requires" not in bad.stderr:
            raise SystemExit("dependency guard failed: " + name)
    subprocess.run(cmd + flags + ["-Iinclude", here / "check.c", "-o", exe], cwd=root, check=True)
    subprocess.run([exe], check=True)
print(root.name, pin["version"], "provider and sandbox checks passed")
