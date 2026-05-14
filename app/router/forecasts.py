from fastapi import APIRouter,HTTPException,Depends,status
from sqlalchemy.orm import Session

from app.crud import forecasts as forecasts_crud
import app.schemas as schemas

from app.database import get_db

router = APIRouter(
    prefix = "/forecasts",
    tags=["Forecasts"]
)

@router.post("/",response_model=schemas.ForecastOut)
def create_forecast(forecast_info : schemas.ForecastCreate , db : Session = Depends(get_db)):

    new_forecasts = forecasts_crud.create_forecasts(db=db,forecast=forecast_info )

    if not new_forecasts  :
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        )
    return new_forecasts


@router.get("/{city_id}",response_model=list[schemas.ForecastOut])
def get_forecasts_by_city_id(city_id : int, db : Session = Depends(get_db)):

    forecasts_info = forecasts_crud.get_forecasts_by_city_id(db=db, city_id=city_id)

    return forecasts_info or []