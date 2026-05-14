from astral import LocationInfo
from astral.sun import sun

from datetime import date
import zoneinfo


def get_sun_times(city):

    tehran_timezone = zoneinfo.ZoneInfo("Asia/Tehran")

    location = LocationInfo(
        name=city.name,
        region="Iran",
        timezone="Asia/Tehran",
        latitude=city.latitude,
        longitude=city.longitude
    )

    s = sun(
        observer=location.observer,
        date=date.today(),
        tzinfo=tehran_timezone
    )

    return {
        "sunrise": s["sunrise"].strftime("%H:%M"),
        "sunset": s["sunset"].strftime("%H:%M")
    }