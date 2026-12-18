"""Validate both source inventories and generate the offline catalog."""
from pathlib import Path
import argparse
import json
import re
import hashlib


def revision():
    return hashlib.sha256((CAT / "systems.json").read_bytes()).hexdigest()

HERE = Path(__file__).resolve().parent
CAT = HERE / "catalog"
A, B = "ArmenionCH2", "despairarc000"
OFF = {79, 82, 100, 137, 165}
TOOLS = ("Porymap · maps", "Porytiles · metatiles", "Poryscript · scripts",
         "Map Studio · Android authoring", "mGBA / libmgba · ROM checks",
         "GNU Arm Embedded · compilation", "Expansion test framework · regression",
         "Aseprite · pixel art", "Tiled · requires conversion",
         "GitHub Actions · CI", "Graphify / ICM · optional navigation")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def closure(records, chosen, exclusive):
    complete = set()
    visiting = set()

    def visit(n):
        require(type(n) is int and n in records, f"Unknown ID {n}")
        require(n not in visiting, f"Dependency cycle at {n}")
        if n in complete:
            return
        visiting.add(n)
        for dep in records[n]["requires"]:
            visit(dep)
        visiting.remove(n)
        complete.add(n)

    for n in chosen:
        visit(n)
    for group in exclusive:
        require(len(complete.intersection(group)) <= 1, f"Competing providers {group}")
    return sorted(complete)


def validate(data):
    rows = data["systems"]
    require([r["id"] for r in rows] == list(range(1, 176)), "Missing or duplicate ID")
    require(len({r["family"] for r in rows}) == 25, "Family count")
    records = {r["id"]: r for r in rows}
    for pair in data["exclusive"]:
        require(len(set(pair)) == len(pair) == 2 and set(pair) <= records.keys(), "Bad conflict")
    for n, row in records.items():
        require(row["status"] in {"source", "editor", "partial", "disabled", "pilot", "idea", "design"}, n)
        require(set(row["origin"]) <= {A, B} and bool(row["paths"]) == bool(row["origin"]), n)
        require(bool(row["origin"]) == (row["status"] != "idea"), n)
        refs = row["requires"] + row["optional"]
        require(n not in refs and set(refs) <= records.keys() and len(set(refs)) == len(refs), n)
        closure(records, [n], data["exclusive"])
    return records


def audit(data, owner, root):
    definitions = {}
    for file in (root / "include/config").glob("*.h"):
        for flag, value in re.findall(r'^\s*#define\s+(\w+)\s+(TRUE|FALSE)\b', file.read_text(), re.M):
            definitions[flag] = value
    for row in data["systems"]:
        if owner not in row["origin"]:
            continue
        for path in row["paths"]:
            require((root / path).exists(), f"{owner} missing {path}")
        for flag in row["flags"]:
            expected = "FALSE" if row["id"] in OFF else "TRUE"
            require(definitions.get(flag) == expected, f"{owner} review {flag}")
    mask = (root / "include/global.fieldmap.h").read_text()
    require(re.search(r'#define MAPGRID_COLLISION_MASK\s+0x0C00', mask), "Review collision mask")


def state(row, owner):
    if row["status"] == "idea":
        return "Idea"
    if owner not in row["origin"]:
        return "Unmapped"
    if row["status"] == "source" and len(row["origin"]) == 1:
        return "Custom"
    return row["status"].capitalize()


def profile(data, owner, chosen):
    require(owner in (A, B), "Unknown owner")
    require(isinstance(chosen, list) and chosen, "Select a capability")
    records = validate(data)
    ids = closure(records, chosen, data["exclusive"])
    review = [n for n in ids if state(records[n], owner) not in ("Source", "Custom", "Editor")]
    return dict(schema=1, kind="planning", catalog=revision(), release=data["pilot"]["release"], owner=owner, selected=sorted(set(chosen)),
                resolved=ids, review=review, snapshots=data["snapshots"])


def markdown(data):
    lines = ["# Atlas subsystem catalog", "",
             "Generated from systems.json. Status describes the recorded evidence, not playability.",
             "Unmapped means no equivalent is indexed here. Dependencies are proposed planning relationships.",
             "Source links use the recorded upstream snapshots. Pilot paths refer to this checkout.", ""]
    current = None
    for row in data["systems"]:
        if current != row["family"]:
            current = row["family"]
            lines.extend(["", "## " + current, "", "| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |",
                          "|---|---|---|---|---|---|---|"])
        links = []
        for owner in row["origin"]:
            base = f'https://github.com/{owner}/pokeemerald-expansion/tree/{data["snapshots"][owner]}/'
            if row["status"] == "pilot":
                links = [f"[local](../{Path(row['paths'][0]).name})"]
                break
            links.append(f"[{owner[0].upper()}]({base}{row['paths'][0]})")
        cells = [f"{row['id']:03}", row["name"], state(row, A), state(row, B)]
        cells.extend(", ".join(map(str, row[k])) for k in ("requires", "optional"))
        lines.append("| " + " | ".join(cells + [" ".join(links)]) + " |")
    lines.extend(["", "## Additional tooling to evaluate", ""] + ["- " + t for t in TOOLS])
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--peer", type=Path)
    parser.add_argument("--write", action="store_true", help="Regenerate catalog/INDEX.md")
    parser.add_argument("--html", type=Path)
    parser.add_argument("--headers", type=Path, help="Write sandbox C flags from --profile")
    parser.add_argument("--profile", type=Path, help="Validate an exported planning profile")
    args = parser.parse_args()
    data = json.loads((CAT / "systems.json").read_text())
    validate(data)
    require(data["pilot"]["release"] == json.loads((HERE / "pin.json").read_text())["version"], "Release mismatch")
    root = HERE.parents[1]
    owner = A if (root / "include/atlas_plan.h").exists() else B
    audit(data, owner, root)
    if args.peer:
        other = B if owner == A else A
        require((args.peer / "include/atlas_plan.h").exists() == (other == A), "Wrong peer")
        audit(data, other, args.peer)
        require((args.peer / "tools/atlas-core/catalog/systems.json").read_bytes()
                == (CAT / "systems.json").read_bytes(), "Catalog mismatch")
    doc = CAT / "INDEX.md"
    if args.write:
        doc.write_text(markdown(data))
    require(doc.read_text() == markdown(data), "Run catalog.py --write")
    if args.profile:
        obj = json.loads(args.profile.read_text())
        expected = profile(data, obj["owner"], obj["selected"])
        require(json.dumps(obj, sort_keys=True) == json.dumps(expected, sort_keys=True),
                "Stale or modified profile")
    if args.headers:
        require(args.profile, "Select a reviewed planning profile first")
        groups = list(data["pilot"]["examples"].items())
        level = max((i for i, (_, ids) in enumerate(groups, 1)
                     if set(ids).intersection(obj["selected"])), default=0)
        flags = ["// Sandbox only. Do not include in the game engine.",
                 "// Profile " + obj["owner"] + " / " + obj["release"]]
        for i, (name, _) in enumerate(groups):
            flags.append(f"#define ATLAS_{name} {int(i < level)}")
        args.headers.write_text("\n".join(flags) + "\n")
    if args.html:
        view = json.loads(json.dumps(data))
        for row in view["systems"]:
            row["states"] = [state(row, game) for game in (A, B)]
        view["tools"] = TOOLS
        view["catalog"] = revision()
        page = (CAT / "viewer.html").read_text()
        args.html.write_text(page.replace("/*DATA*/", json.dumps(view).replace("<", r"\u003c")))
    print(owner, "175 records / 25 families", hashlib.sha256(doc.read_bytes()).hexdigest()[:12])


if __name__ == "__main__":
    main()
