#include "adapter.h"
#include "contract.h"
#include "example.h"

int main(void)
{
    CHECK(Contract() == 0);
    struct AtlasObservation town = AtlasObserveMap(100, MAP_SUN, MAP_TILE);
    CHECK(!AtlasObserveMap(0, MAP_SUN, 0x0c00).passable);
    CHECK(town.seconds == 100);
    CHECK(Exercise(town) == 0);
    CHECK(AtlasWeather_Map(WEATHER_NONE) == SKY_DEFER);
    CHECK(AtlasWeather_Map(WEATHER_ROUTE119_CYCLE) == SKY_DEFER);
    CHECK(AtlasWeather_Map(WEATHER_VOLCANIC_ASH) == SKY_DEFER);
    CHECK(AtlasWeather_Map(WEATHER_DYNAMIC) == SKY_DEFER);
    CHECK(AtlasWeather_Map(WEATHER_SNOW) == SKY_SNOW);
    CHECK(AtlasWeather_Map(WEATHER_RAIN) == SKY_RAIN);
    CHECK(AtlasWeather_Wet(AtlasWeather_Map(WEATHER_RAIN_THUNDERSTORM)));
    CHECK(AtlasWeather_Map(MAP_FOG) == SKY_FOG);
    CHECK(AtlasWeather_Map(MAP_SUN) == SKY_CLEAR);
    return 0;
}
