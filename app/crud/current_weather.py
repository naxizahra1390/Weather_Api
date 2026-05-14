from sqlalchemy.orm import Session
import app.schemas as schemas
from app.models import CurrentWeather
from app.services.sun_service import get_sun_times
from .city import get_city_by_id
from datetime import date



def create_current_weather(db : Session, current_weather : schemas.CurrentWeatherCreate):

    today = date.today()

    weather = get_weather_by_city_id(db=db, city_id=current_weather.city_id)

    if weather and weather.weather_date == today:
        return weather

    if weather and weather.weather_date < today:
            db.delete(weather)
            db.commit()

    current_weather_db = CurrentWeather(
        
        city_id=current_weather.city_id,
        weather = current_weather.weather,
        temperature = current_weather.temperature,
        weather_date = today,
            
    )
        
    db.add(current_weather_db)
    db.commit()
    db.refresh(current_weather_db)
    return current_weather_db



def get_current_weather_by_city_id(db : Session, city_id : int):

    today = date.today()
    
    current_weather = (
        db.query(CurrentWeather)
        .filter(
            CurrentWeather.city_id == city_id,
            CurrentWeather.weather_date == today
        )
        .first()
    )


    if not current_weather :
        return None
    
    
    city = get_city_by_id(city_id=city_id, db=db)

    sun_data = get_sun_times(city)
    
    return {
        "city": city.name,
        "temperature": current_weather.temperature,
        "weather": current_weather.weather,
        "sunrise": sun_data["sunrise"],
        "sunset": sun_data["sunset"]
    }


def get_weather_by_city_id(db : Session, city_id : int):
    weather =(
        db.query(CurrentWeather)
        .filter(
            CurrentWeather.city_id == city_id,
            
        )
        .first()
    )

    return weather