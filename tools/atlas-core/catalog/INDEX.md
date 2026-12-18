# Atlas subsystem catalog

Generated from systems.json. Status describes the recorded evidence, not playability.
Unmapped means no equivalent is indexed here. Dependencies are proposed planning relationships.
Source links use the recorded upstream snapshots. Pilot paths refer to this checkout.


## Core engine

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 001 | Game loop and frame processing | Source | Source |  |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/main.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/main.c) |
| 002 | Task scheduling | Source | Source | 1 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/task.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/task.c) |
| 003 | Memory management | Source | Source |  |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/malloc.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/malloc.c) |
| 004 | Input and controls | Source | Source | 1 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/main.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/main.c) |
| 005 | Random number generation | Source | Source |  |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/random.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/random.c) |
| 006 | Shared event notifications | Pilot | Pilot | 1 |  | [local](../sandbox.h) |
| 007 | Modular configuration and dependencies | Pilot | Pilot |  |  | [local](../profile.h) |

## World time and calendar

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 008 | Real-time clock | Source | Source |  |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/rtc.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/rtc.c) |
| 009 | Persistent simulation time | Custom | Unmapped | 15 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_state.c) |
| 010 | Day and night cycle | Source | Source | 8 | 9 | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/datetime.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/datetime.c) |
| 011 | Calendar and dates | Idea | Idea | 9 |  |  |
| 012 | Seasonal cycles | Design | Unmapped | 11 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/docs/atlas/FULL_PLAN.md) |
| 013 | Time-dependent world events | Partial | Partial | 8 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/time_events.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/time_events.c) |
| 014 | Off-screen simulation and catch-up | Unmapped | Design | 9, 15 | 20 | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/world-time.md) |

## Saving and persistence

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 015 | Native save and load | Source | Source |  |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/save.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/save.c) |
| 016 | Checksums and integrity | Source | Source | 15 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/save.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/save.c) |
| 017 | World seed and generation version | Custom | Unmapped | 15 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_world.c) |
| 018 | Exploration history | Custom | Unmapped | 17 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_state.c) |
| 019 | Persistent world modifications | Design | Unmapped | 15, 16 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/docs/atlas/FULL_PLAN.md) |
| 020 | Persistent individual identities | Partial | Unmapped | 15 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_actor_identity.c) |
| 021 | Modular save migration | Idea | Idea | 16 |  |  |

## Graphics and presentation

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 022 | Tiles and metatiles | Source | Source | 3 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/fieldmap.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/fieldmap.c) |
| 023 | Sprites and object rendering | Source | Source | 3 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/sprite.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/sprite.c) |
| 024 | Palettes and lighting | Source | Source |  |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/palette.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/palette.c) |
| 025 | Animation | Source | Source | 23 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/pokemon_animation.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/pokemon_animation.c) |
| 026 | Particles and field effects | Source | Source | 23 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/field_effect.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/field_effect.c) |
| 027 | Camera and scrolling | Source | Source | 22 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/field_camera.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/field_camera.c) |
| 028 | Environmental visual variation | Custom | Unmapped | 22 | 12 | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_tiles.c) |

## Audio

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 029 | Background music | Source | Source |  |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/sound.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/sound.c) |
| 030 | Sound effects | Source | Source |  |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/sound.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/sound.c) |
| 031 | Pokémon cries | Source | Source | 71 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/sound.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/sound.c) |
| 032 | Environmental ambience | Partial | Partial | 30 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/field_weather.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/field_weather.c) |
| 033 | Dynamic biome music | Idea | Idea | 29 | 57 |  |
| 034 | Directional wildlife sounds | Idea | Idea | 31, 93 |  |  |
| 035 | Adaptive danger music | Unmapped | Design | 29 | 95 | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/danger-and-hazards.md) |

## World generation

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 036 | Deterministic generation | Custom | Unmapped | 17 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_plan.c) |
| 037 | Continents and oceans | Custom | Unmapped | 36 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_plan.c) |
| 038 | Mountains and elevation | Custom | Unmapped | 37 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_mountain.c) |
| 039 | Erosion and landforms | Custom | Unmapped | 38 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_plan.c) |
| 040 | Chunk streaming | Custom | Unmapped | 36, 22 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_stream.c) |
| 041 | Underground and cave generation | Design | Unmapped | 36 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/docs/atlas/FULL_PLAN.md) |
| 042 | Procedural settlements and roads | Idea | Idea | 36, 66 | 48 |  |

## Geographic simulation

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 043 | Rivers and drainage networks | Custom | Unmapped | 38 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_water.c) |
| 044 | Lakes and inland waters | Custom | Unmapped | 38 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_plan.c) |
| 045 | Coastlines and beaches | Custom | Unmapped | 37 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_terrain.c) |
| 046 | Ocean depth and continental shelves | Custom | Unmapped | 37 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_ocean.c) |
| 047 | Soil moisture and water availability | Custom | Unmapped | 43 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_habitat.c) |
| 048 | Geographic region identification | Custom | Unmapped | 37 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_region.c) |
| 049 | Geographic naming and place identity | Custom | Unmapped | 48 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_place.c) |

## Climate and weather

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 050 | Temperature distribution | Custom | Unmapped | 38 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_habitat.c) |
| 051 | Humidity and precipitation | Custom | Unmapped | 38 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_climate.c) |
| 052 | Wind belts and rain shadows | Custom | Unmapped | 38 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_climate.c) |
| 053 | Regional moving weather fronts | Custom | Unmapped | 9, 50, 51 | 12 | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_weather.c) |
| 054 | Native weather rendering | Source | Source | 24 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/field_weather.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/field_weather.c) |
| 055 | Shared weather query | Pilot | Pilot | 7 | 53, 54 | [local](../weather.h) |
| 056 | Extreme weather and natural disasters | Unmapped | Design | 55 | 130 | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/danger-and-hazards.md) |

## Biomes and vegetation

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 057 | Biome classification | Custom | Unmapped | 50, 51 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_terrain.c) |
| 058 | Forests and groves | Custom | Unmapped | 57 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_terrain.c) |
| 059 | Grass and ground vegetation | Custom | Unmapped | 57 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_tiles.c) |
| 060 | Climate-based flowers and blooms | Custom | Unmapped | 57 | 12 | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_tiles.c) |
| 061 | Snow and ice distribution | Custom | Unmapped | 50 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_terrain.c) |
| 062 | Vegetation growth and regeneration | Design | Unmapped | 9 | 55 | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/docs/atlas/FULL_PLAN.md) |
| 063 | Seasonal ecosystem transformation | Idea | Idea | 12, 62 |  |  |

## Maps and interaction

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 064 | Handcrafted maps | Source | Source | 22 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/fieldmap.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/fieldmap.c) |
| 065 | Map connections and warps | Source | Source | 64 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/overworld.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/overworld.c) |
| 066 | Collision and elevation | Source | Source | 22 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/fieldmap.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/fieldmap.c) |
| 067 | Metatile behaviors | Source | Source | 22 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/metatile_behavior.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/metatile_behavior.c) |
| 068 | Interiors and exterior transitions | Source | Source | 65 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/field_door.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/field_door.c) |
| 069 | Transformable terrain | Design | Unmapped | 67 | 19 | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/docs/atlas/FULL_PLAN.md) |
| 070 | Construction and environmental editing | Design | Unmapped | 19, 69 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/docs/atlas/FULL_PLAN.md) |

## Pokémon fundamentals

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 071 | Species database through Generation IX | Source | Source |  |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/pokemon.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/pokemon.c) |
| 072 | Stats, IVs, EVs and natures | Source | Source | 71 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/pokemon.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/pokemon.c) |
| 073 | Types and abilities | Source | Source | 71 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/pokemon.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/pokemon.c) |
| 074 | Evolution and form changes | Source | Source | 71 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/evolution_scene.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/evolution_scene.c) |
| 075 | Experience and leveling | Source | Source | 72 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/pokemon.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/pokemon.c) |
| 076 | Moves and learnsets | Source | Source | 71 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/pokemon.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/pokemon.c) |
| 077 | Shininess, gender and individuality | Source | Source | 71 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/pokemon.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/pokemon.c) |

## Wild Pokémon spawning

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 078 | Traditional random encounters | Source | Source | 71, 5 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/wild_encounter.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/wild_encounter.c) |
| 079 | Expansion visible encounters | Disabled | Disabled | 71, 23 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/wild_encounter_ow.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/wild_encounter_ow.c) |
| 080 | Procedural habitat spawning | Custom | Unmapped | 85, 71 | 82, 83 | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_pokemon.c) |
| 081 | Visible wandering wildlife | Custom | Unmapped | 80, 93, 23 | 94 | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_wildlife.c) |
| 082 | Time-dependent encounters | Disabled | Disabled | 10, 71 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/wild_encounter.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/wild_encounter.c) |
| 083 | Weather-dependent encounters | Unmapped | Design | 55, 71 |  | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/rare-finds.md) |
| 084 | Rare and unique encounter conditions | Unmapped | Design | 71 | 83, 97 | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/rare-finds.md) |

## Pokémon ecology

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 085 | Habitat suitability | Custom | Unmapped | 57 | 55, 10 | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_pokemon.c) |
| 086 | Population simulation | Design | Unmapped | 85, 14 | 87, 109 | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/docs/atlas/FULL_PLAN.md) |
| 087 | Predator and prey relationships | Unmapped | Design | 86 |  | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/wild-pokemon.md) |
| 088 | Food availability and consumption | Unmapped | Design | 9 |  | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/survival-hunger.md) |
| 089 | Territorial behavior | Unmapped | Design | 94 |  | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/wild-pokemon.md) |
| 090 | Migration and seasonal movement | Idea | Idea | 86, 12 |  |  |
| 091 | Population recovery and ecological balance | Idea | Idea | 86, 88 |  |  |

## Creature behavior

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 092 | Basic wandering and movement | Source | Source | 66 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/event_object_movement.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/event_object_movement.c) |
| 093 | Creature identity and runtime | Custom | Unmapped | 23 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_actor_runtime.c) |
| 094 | Passive, skittish and aggressive behavior | Unmapped | Design | 92 | 95, 103, 101 | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/wild-pokemon.md) |
| 095 | Sight and threat detection | Partial | Partial | 66 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/trainer_see.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/trainer_see.c) |
| 096 | Goal-directed navigation | Idea | Idea | 66, 92 | 126 |  |
| 097 | Creature memory and recognition | Unmapped | Design | 20 | 99 | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/notable-pokemon.md) |
| 098 | Group, herd and pack behavior | Idea | Idea | 93, 96 |  |  |

## Companionship

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 099 | Friendship | Source | Source | 71 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/pokemon.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/pokemon.c) |
| 100 | Following Pokémon | Disabled | Disabled | 71, 92 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/follower_helper.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/follower_helper.c) |
| 101 | Feeding and food preferences | Unmapped | Design | 71, 134 |  | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/survival-hunger.md) |
| 102 | Trust and bonding | Design | Unmapped | 99 | 101 | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/docs/atlas/FULL_PLAN.md) |
| 103 | Fear and aggression | Unmapped | Design | 94 |  | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/wild-pokemon.md) |
| 104 | Befriending without battling | Design | Unmapped | 102 | 97 | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/docs/atlas/FULL_PLAN.md) |
| 105 | Individual relationship history | Unmapped | Design | 97, 102 |  | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/notable-pokemon.md) |

## Breeding and lifecycle

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 106 | Daycare and breeding | Source | Source | 71 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/daycare.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/daycare.c) |
| 107 | Egg generation and hatching | Source | Source | 106 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/egg_hatch.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/egg_hatch.c) |
| 108 | Genetic inheritance | Source | Source | 106, 72 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/daycare.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/daycare.c) |
| 109 | Wild reproduction | Idea | Idea | 86, 108 |  |  |
| 110 | Natural growth and maturation | Unmapped | Design | 20, 9 | 74 | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/notable-pokemon.md) |
| 111 | Injury and recovery | Unmapped | Design | 9 |  | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/notable-pokemon.md) |
| 112 | Persistent family relationships | Idea | Idea | 20, 108 |  |  |

## Battle

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 113 | Turn-based combat | Source | Source | 72, 73, 76 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/battle_main.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/battle_main.c) |
| 114 | Singles, doubles and multi battles | Source | Source | 113 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/battle_main.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/battle_main.c) |
| 115 | Battle AI and trainer strategy | Source | Source | 113 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/battle_ai_main.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/battle_ai_main.c) |
| 116 | Status, damage and field conditions | Source | Source | 113 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/battle_util.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/battle_util.c) |
| 117 | Mega Evolution, Z-Moves and Dynamax | Source | Source | 113 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/battle_util.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/battle_util.c) |
| 118 | Capture and escape | Source | Source | 113 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/battle_script_commands.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/battle_script_commands.c) |
| 119 | Real-time overworld conflict | Design | Unmapped | 92, 76 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/docs/atlas/FULL_PLAN.md) |

## Traversal

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 120 | Walking, running and cycling | Source | Source | 66 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/field_player_avatar.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/field_player_avatar.c) |
| 121 | Surfing and diving | Source | Source | 120 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/field_player_avatar.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/field_player_avatar.c) |
| 122 | Flying and fast travel | Source | Source | 120 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/field_move.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/field_move.c) |
| 123 | Climbing and jumping | Unmapped | Design | 120 |  | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/traversal.md) |
| 124 | Rideable Pokémon | Unmapped | Design | 120, 71 | 102 | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/traversal.md) |
| 125 | Free aerial exploration | Unmapped | Design | 124 |  | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/traversal.md) |
| 126 | Terrain-dependent stamina costs | Unmapped | Design | 120, 129 |  | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/traversal.md) |

## Survival

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 127 | Hunger and nutrition | Unmapped | Design | 9, 134 | 139 | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/survival-hunger.md) |
| 128 | Thirst and hydration | Idea | Idea | 9 |  |  |
| 129 | Stamina and exhaustion | Unmapped | Design | 127 |  | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/traversal.md) |
| 130 | Environmental exposure | Design | Unmapped | 55 | 128 | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/docs/atlas/FULL_PLAN.md) |
| 131 | Sleep and resting | Design | Unmapped | 9 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/docs/atlas/FULL_PLAN.md) |
| 132 | Player injury and recovery | Design | Unmapped | 9 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/docs/atlas/FULL_PLAN.md) |
| 133 | Fainting, rescue and continuity | Unmapped | Design | 113 | 143, 127 | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/fainting.md) |

## Items and resources

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 134 | Bag and items | Source | Source |  |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/item_menu.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/item_menu.c) |
| 135 | Held items and equipment effects | Source | Source | 71 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/item.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/item.c) |
| 136 | Berry planting and harvesting | Source | Source | 8 | 55 | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/berry.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/berry.c) |
| 137 | Advanced berry farming | Disabled | Disabled | 136 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/berry.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/berry.c) |
| 138 | Fishing and gathering | Source | Source | 134 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/fishing.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/fishing.c) |
| 139 | Cooking and food preparation | Unmapped | Design | 134 |  | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/survival-hunger.md) |
| 140 | Materials and crafting | Idea | Idea | 134 |  |  |

## NPCs and social simulation

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 141 | NPC movement and object events | Source | Source | 92 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/event_object_movement.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/event_object_movement.c) |
| 142 | Dialogue and scripting | Source | Source |  |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/script.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/script.c) |
| 143 | Daily schedules | Unmapped | Design | 9, 141 | 55 | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/npc-life.md) |
| 144 | Occupations and needs | Unmapped | Design | 143 |  | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/npc-life.md) |
| 145 | Social relationships and reputation | Unmapped | Design | 141 |  | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/npc-life.md) |
| 146 | News, rumors and information sharing | Partial | Partial | 142 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/tv.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/tv.c) |
| 147 | NPC travel and autonomous decisions | Unmapped | Design | 143, 96 |  | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/npc-life.md) |

## Economy and settlements

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 148 | Currency and transactions | Source | Source |  |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/money.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/money.c) |
| 149 | Shops and trading | Source | Source | 148, 134 | 150 | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/shop.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/shop.c) |
| 150 | Dynamic prices and supply | Idea | Idea | 149 |  |  |
| 151 | Agriculture and production | Idea | Idea | 136 |  |  |
| 152 | Settlement resource management | Idea | Idea | 151 |  |  |
| 153 | Housing, decoration and secret bases | Source | Source | 64 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/secret_base.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/secret_base.c) |
| 154 | Settlement growth | Idea | Idea | 152 | 150 |  |

## Progression and activities

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 155 | Trainers and rematches | Source | Source | 113 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/trainer_see.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/trainer_see.c) |
| 156 | Gyms, badges and leagues | Source | Source | 155 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/gym_leader_rematch.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/gym_leader_rematch.c) |
| 157 | Optional trainer challenges | Unmapped | Design | 155, 142 |  | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/trainers.md) |
| 158 | Environmental storytelling and discoveries | Unmapped | Design | 64 |  | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/features/lore.md) |
| 159 | Legendary encounters and world events | Partial | Partial | 71 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/roamer.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/roamer.c) |
| 160 | Contests, ribbons and minigames | Source | Source | 71 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/contest.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/contest.c) |
| 161 | Battle Frontier and challenge facilities | Source | Source | 113 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/battle_frontier.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/battle_frontier.c) |

## Interface and exploration

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 162 | Party, storage and summary | Source | Source | 71 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/party_menu.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/party_menu.c) |
| 163 | Pokédex and species information | Source | Source | 71 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/pokedex.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/pokedex.c) |
| 164 | PokéNav and regional navigation | Source | Source | 64 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/pokenav.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/pokenav.c) |
| 165 | DexNav | Disabled | Disabled | 71 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/dexnav.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/dexnav.c) |
| 166 | Procedural map and zoom | Custom | Unmapped | 36 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_map.c) |
| 167 | Fog of war and discovery journal | Custom | Unmapped | 18, 166 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/atlas_state.c) |
| 168 | Survival and environment HUD | Idea | Idea | 24 | 55, 127 |  |

## Connectivity and development

| ID | System | ArmenionCH2 | despairarc000 | Requires | Optional | Evidence |
|---|---|---|---|---|---|---|
| 169 | Link battles, trades and Union Room | Source | Source | 71 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/link.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/link.c) |
| 170 | Record mixing and Mystery Gift | Source | Source | 15 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/src/record_mixing.c) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/src/record_mixing.c) |
| 171 | World seed export and sharing | Design | Unmapped | 17 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/docs/atlas/FULL_PLAN.md) |
| 172 | Cooperative shared-world exploration | Design | Unmapped | 171, 169 |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/docs/atlas/FULL_PLAN.md) |
| 173 | Android Map Studio | Unmapped | Editor |  | 64 | [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/tools/map-studio/README.md) |
| 174 | Automated tests and debugging | Source | Source |  |  | [A](https://github.com/ArmenionCH2/pokeemerald-expansion/tree/b9a3fb0fd1421e2adfba392b19ff95b583245fd9/test/battle) [D](https://github.com/despairarc000/pokeemerald-expansion/tree/85c00f15296d9af1feac72a52f947f0b12df6b32/test/battle) |
| 175 | Cross-game compatibility verification | Pilot | Pilot | 7 |  | [local](../verify.py) |

## Additional tooling to evaluate

- Porymap · maps
- Porytiles · metatiles
- Poryscript · scripts
- Map Studio · Android authoring
- mGBA / libmgba · ROM checks
- GNU Arm Embedded · compilation
- Expansion test framework · regression
- Aseprite · pixel art
- Tiled · requires conversion
- GitHub Actions · CI
- Graphify / ICM · optional navigation
