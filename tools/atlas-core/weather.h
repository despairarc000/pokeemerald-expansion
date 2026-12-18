#ifndef ATLAS_CORE_WEATHER_H
#define ATLAS_CORE_WEATHER_H

#include <stdint.h>

#define ATLAS_WEATHER_API 1

// A query is a snapshot. The caller owns the world clock and region IDs.
// Unhandled weather stays under engine control. Never silently clear it.
enum AtlasSky {
    SKY_DEFER, SKY_CLEAR, SKY_RAIN, SKY_SNOW, SKY_FOG, SKY_OVERCAST, SKY_STORM
};

struct AtlasConditions {
    uint32_t seed, region, period;
    uint8_t precipitation, cold; // 0..255 weight and local freezing flag
    enum AtlasSky fixed;
};

static inline enum AtlasSky AtlasWeather_Query(struct AtlasConditions q)
{
    if (q.fixed != SKY_DEFER)
        return q.fixed;
    // Stateless integer mixing. No game RNG draws or mutable save state.
    uint32_t x = q.seed ^ (q.region * 0x9e3779b9u) ^ (q.period * 0x85ebca6bu);
    x ^= x >> 16;
    x *= 0x7feb352du;
    x ^= x >> 15;
    x *= 0x846ca68bu;
    x ^= x >> 16;
    if (!q.precipitation || (q.precipitation < 255 && (x >> 24) >= q.precipitation))
        return SKY_CLEAR;
    return q.cold ? SKY_SNOW : SKY_RAIN;
}

static inline int AtlasWeather_Wet(enum AtlasSky sky)
{
    return sky == SKY_RAIN || sky == SKY_STORM;
}
#endif
