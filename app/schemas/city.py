from pydantic import BaseModel
from .current_weather import CurrentWeatherOut
from .forecasts import ForecastOut


class CityBase(BaseModel):
    name: str
    latitude :float
    longitude : float


class CityCreate(CityBase):
    pass


class CityOut(CityBase):
    id: int

class CityDetailedOut(CityBase):
    id : int
    name : str
    weathers : list[CurrentWeatherOut]
    forecasts : list[ForecastOut]

    class Config:
        from_attributes = True