# Atlas subsystem explorer · 0.2.0

[Browse the 175 entries](catalog/INDEX.md) or generate the searchable offline
viewer. These tools live outside the engine. They allocate no game save sectors
and make no change to either ROM. Run these commands from the checkout root
with Python 3.10+, a C11 host compiler and GNU-compatible linker.

```sh
python3 tools/atlas-core/verify.py
python3 tools/atlas-core/catalog.py --html /tmp/Atlas.html
# Optional, with a trusted sibling checkout containing the same release
python3 tools/atlas-core/verify.py --peer ../other-checkout
# Optional, with GNU Arm Embedded GCC, binutils and Python unicorn
python3 tools/atlas-core/thumb.py
```

Open the generated file in a browser. Search by ID, flag, name or file.
Choose the target game, add desired capabilities and inspect dependencies.
Each game gets a separate temporary draft. The exporter includes all required
IDs once and marks unavailable, disabled, partial and experimental items for
review. Optional edges never enable another system. Choose just one visible
spawn owner for the area in a profile. No draft is saved automatically.

```sh
python3 tools/atlas-core/catalog.py --profile draft.json --headers /tmp/atlas-options.h
```

The JSON is a planning document. The optional header controls only the four
sandbox examples. A direct selection in an example group enables that group
and earlier groups. Other selections remain catalog items. Include the
generated header before sandbox.h in a standalone harness. Default is all
off. The validator rejects stale catalog hashes, versions, unknown IDs,
conflicts and tampered derived lists. Hardware usage is unmeasured.

## How to read or extend the inventory

The source of truth is catalog/systems.json. IDs remain stable. The two
snapshots identify the original sources and design notes. Pilot paths are
local to this release. A source link is an entry point for inspection,
not certification of a fully operational gameplay loop. Design links include
aspirations, including parked ideas. Nothing here promotes a feature ladder.
The table's planning edges indicate one reasonable sequence, not a computed
engine call graph. Source availability does not confer redistribution rights.
Review upstream licenses, credits and asset permissions before porting.

Use `python3 tools/atlas-core/catalog.py --write` after reviewing edits.
Update counts, snapshots, tests and the index together when expanding the
registry. The command checks the expected paths, collision mask and selected
configuration flags. Both checkouts must agree on the inventory for paired
verification. The catalog's review block records pending measurement fields.
Do not interpret an unknown value as zero.

## Portability boundary

- WORLD supplies an observation of elapsed local time, sky and basic access.
  ArmenionCH2 reads the native clock, generated terrain and regional fronts.
  Its old experimental forecast remains a test only. The authored adapter
  receives the caller's clock, resolved map weather and raw map tile.
  Scripted or unknown weather defers to the engine. Neither adapter advances
  time, rerolls weather or commits to an offline clock policy.
- CREATURE expects one eligible actor and a caller-owned offering. The same
  interaction consumes one fruit, emits one notification and changes future
  approaches. The seven-byte demonstration record checks version, identity
  and accidental corruption. It does not implement permanent game saves.
- LIFE illustrates hunger, berry consumption, rest and a home schedule.
  REGION transfers an existing individual between patches and updates a
  scarcity signal. These bounded examples have no background scheduler.
  Their numbers are fixtures, not accepted survival or economy rules.
- Host checks generate a generation-27 spawn from seed 123 and sample
  Littleroot Town map data. Static collision checks cannot replace movement
  and occupancy rules. The CPU harness executes shared code across 64 seeds.
  It does not boot a game or test GBA graphics and peripherals.

## Release and integration

Release 0.1.0 tested weather alone. Version 0.2.0 adds the registry, adapter
observations, profile guards and sandbox. For a new shared release review
the portable headers listed by pin.py, exercise examples and update the
release and history in systems.json. Run `python3 tools/atlas-core/pin.py X.Y.Z`
after review. Hashes detect drift and do not authenticate the author.

To transfer a release, inspect a trusted commit and copy the portable
headers, pin, catalog, documentation and verification scripts. Keep each
game's own adapter.h and check.c. Run paired verification, review the diff
and commit separately. Revert the tooling commit to remove the package.
Never copy a save, game map, ROM or another game's generated assets.

Before any engine connection, confirm the authored clock policy and relevant
feature ladder, pass the emulator baseline and encounter checks, then measure
linked ROM, RAM, cycles, stack and save layout. Test map transitions, reload,
weather ownership, actor cleanup, disabled builds and rollback. Do not
allocate save space until measurements and a migration plan exist.
