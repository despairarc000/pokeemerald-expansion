#include "weather.h"
#if ATLAS_WEATHER_API != 1
#error Review adapter before changing weather API
#endif
#define CHECK(expr) do { if (!(expr)) return __LINE__; } while (0)
static int Contract(void)
{
    struct AtlasConditions q = {123, 7, 0, 128, 0, SKY_DEFER};
    unsigned wet = 0;
    enum AtlasSky first = AtlasWeather_Query(q);
    for (; q.period < 64; q.period++) {
        enum AtlasSky sky = AtlasWeather_Query(q);
        CHECK(sky == SKY_RAIN || sky == SKY_CLEAR);
        wet += AtlasWeather_Wet(sky);
    }
    CHECK(wet > 0 && wet < 64);
    q.period = 0;
    CHECK(AtlasWeather_Query(q) == first);
    q.precipitation = 0;
    CHECK(AtlasWeather_Query(q) == SKY_CLEAR);
    q.precipitation = 255;
    CHECK(AtlasWeather_Query(q) == SKY_RAIN);
    q.cold = 1;
    CHECK(AtlasWeather_Query(q) == SKY_SNOW);
    q.fixed = SKY_FOG;
    CHECK(AtlasWeather_Query(q) == SKY_FOG);
    return 0;
}
