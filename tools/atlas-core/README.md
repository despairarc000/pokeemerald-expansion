# Atlas weather pilot

Run `python3 tools/atlas-core/verify.py` from either checkout with Python 3
and a C11 compiler. Add `--peer ../other-checkout` to compare pins and run
both suites with a trusted second checkout. Optional CPU check with GNU
Arm Embedded tools and Python Unicorn: `python3 tools/atlas-core/thumb.py`.

## Ownership and transfer

This directory is an isolated pilot outside the ROM build. The shared
public API is in weather.h. The portable release consists of weather.h,
contract.h and pin.json. Each checkout owns its adapter.h and check.c.
The pins allow independent upgrades. They detect drift, not authenticity.

To port a tested release from a trusted sibling at a reviewed commit,
start with a clean working tree, set PEER to its path and REV to its commit,
then run from the receiving repository root:

```sh
git -C "$PEER" archive "$REV" tools/atlas-core/{weather.h,contract.h,pin.json} | tar -x
git diff -- tools/atlas-core
python3 tools/atlas-core/verify.py --peer "$PEER"
```

Use Bash and check that the peer checkout is at REV. For a new release,
change the shared code and tests together, bump pin.json version and use
sha256sum on both headers to refresh their entries. Bump ATLAS_WEATHER_API
for incompatible changes and review both adapters. Never copy world state,
save layouts or game-specific maps. Repeat this boundary for future systems
only when there is a second consumer. No third repository is required.

## Integration boundary

- Procedural baseline b9a3fb0f has AtlasPlanSample and AtlasHabitat. The
  pilot interprets rain as an ordinal weight and cold as temperature below
  70. This is experimental tuning. The game owns stable region IDs, world
  seed and period derived from its clock. Reusing them preserves forecasts.
- Authored baseline 85c00f15 has map weather and scripted cycles. Read the
  resolved weather. Leave special effects alone. SKY_DEFER means unknown,
  so consumers must check it before treating a location as dry.
- The query allocates no persistent storage, touches no game RNG and
  dispatches no events. Call on region or period changes, never per tile.
  A future game-side controller can compare old and new sky and publish
  changes. No controller, clock, save migration or render hook ships here.
  Omitting the header excludes the pilot entirely.
- Host tests exercise actual climate transport or map JSON plus engine
  constants. The CPU check covers the shared code only. Before enabling
  gameplay, measure linked ROM, RAM, stack and cycles, validate map changes,
  reloads and special weather on a GBA emulator, and respect each fork's gates.
