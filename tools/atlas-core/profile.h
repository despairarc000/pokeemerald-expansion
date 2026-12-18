#ifndef ATLAS_CORE_PROFILE_H
#define ATLAS_CORE_PROFILE_H

// Explicit opt-in for the standalone sandbox. No defaults enter engine code.
#ifndef ATLAS_WORLD
#define ATLAS_WORLD 0
#endif
#ifndef ATLAS_CREATURE
#define ATLAS_CREATURE 0
#endif
#ifndef ATLAS_LIFE
#define ATLAS_LIFE 0
#endif
#ifndef ATLAS_REGION
#define ATLAS_REGION 0
#endif
#if ATLAS_CREATURE && !ATLAS_WORLD
#error ATLAS_CREATURE requires ATLAS_WORLD
#endif
#if ATLAS_LIFE && !ATLAS_CREATURE
#error ATLAS_LIFE requires ATLAS_CREATURE
#endif
#if ATLAS_REGION && !ATLAS_LIFE
#error ATLAS_REGION requires ATLAS_LIFE
#endif
#endif
