#ifndef ATLAS_CORE_SANDBOX_H
#define ATLAS_CORE_SANDBOX_H

#include "profile.h"
#if ATLAS_WORLD
#include "weather.h"

// Snapshot inputs are owned by the local provider. No RTC or RNG side effects.
struct AtlasObservation {
    uint32_t seconds;
    enum AtlasSky sky;
    uint8_t passable;
};

enum AtlasNotice { AC_WAIT, AC_AVOID, AC_APPROACH, AC_FED, AC_FLEE, AC_REST };
typedef void (*AtlasNotify)(enum AtlasNotice, uint32_t);

static inline int AtlasCanEnter(struct AtlasObservation site)
{
    return site.passable && site.sky != SKY_DEFER && site.sky != SKY_STORM;
}

#if ATLAS_CREATURE
struct AtlasCompanion {
    uint32_t id;
    uint8_t trust;
};

// Caller supplies one eligible, nearby actor and one inventory slot.
// A notification occurs only after committing a successful interaction.
static inline enum AtlasNotice AtlasMeet(struct AtlasCompanion *actor,
    struct AtlasObservation site, uint8_t *offering, AtlasNotify notify)
{
    if (!actor || !actor->id || site.sky == SKY_DEFER)
        return AC_WAIT;
    if (!AtlasCanEnter(site))
        return AC_AVOID;
    if (offering && *offering && actor->trust < 255) {
        --*offering;
        actor->trust++;
        if (notify)
            notify(AC_FED, actor->id);
        return AC_FED;
    }
    return actor->trust ? AC_APPROACH : AC_FLEE;
}

// Standalone versioned fixture only. No SaveBlock or flash writes.
#define ATLAS_MEMORY_BYTES 7
static inline int AtlasRemember(const struct AtlasCompanion *actor, uint8_t *out, unsigned size)
{
    if (!actor || !actor->id || !out || size < ATLAS_MEMORY_BYTES)
        return 0;
    out[0] = 1;
    out[5] = actor->trust;
    out[6] = out[0] ^ out[5];
    for (unsigned i = 0; i < 4; i++) {
        out[i+1] = actor->id >> (8*i);
        out[6] ^= out[i+1];
    }
    return 1;
}

static inline int AtlasRecall(struct AtlasCompanion *actor, const uint8_t *in, unsigned size)
{
    if (!actor || !in || size != ATLAS_MEMORY_BYTES || in[0] != 1)
        return 0;
    uint32_t id = 0;
    uint8_t check = in[0] ^ in[5];
    for (unsigned i = 0; i < 4; i++) {
        id |= (uint32_t)in[i+1] << (8*i);
        check ^= in[i+1];
    }
    if (!id || id != actor->id || check != in[6])
        return 0;
    actor->trust = in[5];
    return 1;
}
#endif

#if ATLAS_LIFE
// One call per local gameplay interval. No offline catch-up.
// Hunger: 0 fed, 1 hungry, 2 starving. Zero stamina blocks travel.
struct AtlasRoutine {
    uint8_t hunger, stamina, berries, home;
};

static inline enum AtlasNotice AtlasRoutineStep(struct AtlasRoutine *r,
    struct AtlasObservation site, uint32_t daySeconds, int travel)
{
    if (!r || daySeconds < 4 || site.sky == SKY_DEFER)
        return AC_WAIT;
    uint32_t phase = site.seconds % daySeconds;
    r->home = phase < daySeconds/4 || phase >= daySeconds - daySeconds/4
              || site.sky == SKY_STORM;
    if (r->hunger < 2)
        r->hunger++;
    if (r->hunger == 2 && r->berries) {
        r->berries--;
        r->hunger = 0;
    }
    if (travel && AtlasCanEnter(site) && r->stamina && r->hunger < 2) {
        r->stamina--;
        return AC_APPROACH;
    }
    if (r->stamina < 255 && r->hunger < 2)
        r->stamina++;
    return AC_REST;
}
#endif

#if ATLAS_REGION
// Illustrative two-site model. Transfer an existing individual, never
// synthesize a population, food or currency. Price is a scarcity signal.
struct AtlasPatch {
    uint8_t population, food, price;
};
static inline int AtlasMigrate(struct AtlasPatch *from, struct AtlasPatch *to)
{
    if (!from || !to || from == to || !from->population || from->food ||
        to->population >= to->food)
        return 0;
    from->population--;
    to->population++;
    from->price = 1 + from->population;
    to->price = 1;
    return 1;
}
#endif
#endif
#endif
