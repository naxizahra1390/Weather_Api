from pydantic import BaseModel
from datetime import date


class ForecastBase(BaseModel):
    weather: str
    temperature: int


class ForecastCreate(ForecastBase):
    city_id: int

class ForecastOut(ForecastBase):
    id: int
    day: str
    forecast_date: date
    

    
    class Config:
        from_attributes = True
