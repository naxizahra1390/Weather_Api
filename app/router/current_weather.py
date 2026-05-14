from fastapi import APIRouter,HTTPException,Depends,status
from sqlalchemy.orm import Session
from app.services.sun_service import get_sun_times
from .city import get_city_by_id

from app.crud import current_weather as weather_crud
import app.schemas as schemas

from app.database import get_db

router = APIRouter(
    prefix = "/weather",
    tags=["Current Weather"]
)

@router.post("/",response_model=schemas.CurrentWeatherOut)
def create_current_weather(weather : schemas.CurrentWeatherCreate , db : Session = Depends(get_db)):

    new_current_weather = weather_crud.create_current_weather(db=db,current_weather=weather )

    if not new_current_weather  :
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        )
    return new_current_weather


@router.get("/{city_id}",response_model=schemas.CurrentWeatherResponse)
def get_weather_by_city_id(city_id : int, db : Session = Depends(get_db)):

    weather_info = weather_crud.get_current_weather_by_city_id(db=db, city_id=city_id)

    if not weather_info :
                raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
        )

    return weather_info