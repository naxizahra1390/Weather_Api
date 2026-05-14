from sqlalchemy.orm import Session
import app.schemas as schemas
from app.models import Forecast
from datetime import date, timedelta

def create_forecasts(db : Session, forecast : schemas.ForecastCreate):

    forecasts = get_forecasts_by_city_id(db=db, city_id=forecast.city_id)
    today = date.today()
    
    for f in forecasts:
        if f.forecast_date < today :
            db.delete(forecast)
    db.commit()

    forecasts = get_forecasts_by_city_id(db=db, city_id=forecast.city_id)

    if forecasts:
        last_date = forecasts[-1].forecast_date
    
    else:
        last_date = today
    
    new_date = last_date + timedelta(days=1)

    
    forecast_db = Forecast(

            city_id=forecast.city_id,
            weather = forecast.weather,
            temperature = forecast.temperature,
            forecast_date = new_date,
            day = new_date.strftime("%A")
        
        )
    
    db.add(forecast_db)
    db.commit()
    db.refresh(forecast_db)
    return forecast_db



def get_forecasts_by_city_id(db : Session, city_id : int):

    forecast = db.query(Forecast).filter(
        Forecast.city_id == city_id
    ).order_by(Forecast.forecast_date).all()

    
    return forecast or []