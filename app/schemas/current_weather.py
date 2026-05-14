from pydantic import BaseModel
from datetime import date, time


class CurrentWeatherBase(BaseModel):
    weather: str
    temperature: int


class CurrentWeatherCreate(CurrentWeatherBase):
    city_id: int


class CurrentWeatherOut(CurrentWeatherBase):
    id: int
    weather_date : date

class CurrentWeatherResponse(CurrentWeatherBase):
    sunrise: str
    sunset: str

    class Config:
        from_attributes = True
