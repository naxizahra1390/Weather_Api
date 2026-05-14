from fastapi import APIRouter,HTTPException,Depends,status
from sqlalchemy.orm import Session

from app.crud import city as city_crud
import app.schemas as schemas

from app.database import get_db

router = APIRouter(
    prefix = "/city",
    tags=["City"]
)

@router.post("/",response_model=schemas.CityOut)
def create_city(city_data : schemas.CityCreate , db : Session = Depends(get_db)):

    new_city = city_crud.create_city(db=db,city=city_data )

    if not new_city  :
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        )
    return new_city

@router.get("/",response_model=list[schemas.CityOut])
def get_cities( db : Session = Depends(get_db)):
    cities = city_crud.get_cities(db=db)
    
    return cities or []

@router.get("/{city_id}",response_model=schemas.CityOut)
def get_city_by_id(city_id : int, db : Session = Depends(get_db)):

    city_info = city_crud.get_city_by_id(db=db, city_id=city_id)

    if city_info is None :
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="City Not Found")
    return city_info


@router.get("/id/{city}", response_model=schemas.CityOut)
def get_id_city(city : str, db : Session = Depends(get_db)):
    id_city = city_crud.get_id_city(db=db, city=city)

    if not id_city :
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="City  id Not Found")
    return id_city
