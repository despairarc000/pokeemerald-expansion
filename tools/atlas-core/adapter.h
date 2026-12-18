#ifndef ATLAS_MAP_WEATHER_ADAPTER_H
#define ATLAS_MAP_WEATHER_ADAPTER_H
#include "weather.h"
#include "sandbox.h"
#include "constants/weather.h"

// Pass resolved overworld weather, never a coordinate event ID.
// Scripted cycles, indoor maps and special effects retain engine ownership.
static inline enum AtlasSky AtlasWeather_Map(enum OverworldWeather weather)
{
    struct AtlasConditions q = {0};
    switch (weather) {
    case WEATHER_SUNNY: q.fixed = SKY_CLEAR; break;
    case WEATHER_RAIN:
    case WEATHER_DOWNPOUR: q.fixed = SKY_RAIN; break;
    case WEATHER_RAIN_THUNDERSTORM: q.fixed = SKY_STORM; break;
    case WEATHER_SNOW: q.fixed = SKY_SNOW; break;
    case WEATHER_FOG_HORIZONTAL:
    case WEATHER_FOG_DIAGONAL: q.fixed = SKY_FOG; break;
    case WEATHER_SHADE: q.fixed = SKY_OVERCAST; break;
    default: return SKY_DEFER;
    }
    return AtlasWeather_Query(q);
}

#if ATLAS_WORLD
static inline struct AtlasObservation AtlasObserveMap(uint32_t seconds,
    enum OverworldWeather weather, uint16_t tile)
{
    // MAPGRID_COLLISION_MASK from global.fieldmap.h. Static land test only.
    struct AtlasObservation site = {seconds, AtlasWeather_Map(weather), !(tile & 0x0c00)};
    return site;
}
#endif
#endif
