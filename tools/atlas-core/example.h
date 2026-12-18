#ifndef ATLAS_EXAMPLE_H
#define ATLAS_EXAMPLE_H
#include "sandbox.h"
#if ATLAS_CREATURE
static unsigned deliveries;
static void Report(enum AtlasNotice event, uint32_t id)
{
    if (event == AC_FED && id == 0xf135798bu)
        deliveries++;
}
static int Exercise(struct AtlasObservation site)
{
    struct AtlasCompanion actor = {0xf135798bu, 0};
    uint8_t bytes[ATLAS_MEMORY_BYTES], fruit = 1;
    deliveries = 0;
    CHECK(AtlasMeet(&actor, site, 0, 0) == AC_FLEE);
    CHECK(AtlasMeet(&actor, site, &fruit, Report) == AC_FED);
    CHECK(!fruit && deliveries == 1 && actor.trust == 1);
    CHECK(AtlasRemember(&actor, bytes, sizeof bytes));
    actor.trust = 0;
    CHECK(!AtlasRecall(&actor, bytes, 6));
    bytes[0] = 2;
    CHECK(!AtlasRecall(&actor, bytes, sizeof bytes));
    bytes[0] = 1;
    bytes[5] ^= 1;
    CHECK(!AtlasRecall(&actor, bytes, sizeof bytes) && !actor.trust);
    bytes[5] ^= 1;
    CHECK(AtlasRecall(&actor, bytes, sizeof bytes));
    CHECK(AtlasMeet(&actor, site, &fruit, Report) == AC_APPROACH);
    CHECK(deliveries == 1);
#if ATLAS_LIFE
    struct AtlasRoutine routine = {0,1,1,0};
    site.seconds = 50;
    CHECK(AtlasRoutineStep(&routine, site, 100, 1) == AC_APPROACH);
    CHECK(!routine.home && !routine.stamina);
    site.seconds = 80;
    CHECK(AtlasRoutineStep(&routine, site, 100, 1) == AC_REST);
    CHECK(routine.home && routine.stamina && !routine.berries && !routine.hunger);
#endif
#if ATLAS_REGION
    struct AtlasPatch dry = {2,0,1}, lush = {0,1,1};
    CHECK(AtlasMigrate(&dry, &lush));
    CHECK(dry.population == 1 && lush.population == 1 && dry.price == 2);
    CHECK(!AtlasMigrate(&dry, &lush));
#endif
    site.sky = SKY_STORM;
    fruit = 1;
    CHECK(AtlasMeet(&actor, site, &fruit, Report) == AC_AVOID);
    site.sky = SKY_DEFER;
    CHECK(AtlasMeet(&actor, site, &fruit, Report) == AC_WAIT);
    CHECK(fruit == 1 && deliveries == 1);
    return 0;
}
#endif
#endif
