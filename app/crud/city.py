from sqlalchemy.orm import Session
import app.schemas as schemas
from app.models import City

def create_city(db : Session, city : schemas.CityCreate):

    city = City(
        name = city.name,
        latitude = city.latitude,
        longitude = city.longitude
    )

    db.add(city)
    db.commit()
    db.refresh(city)
    return city


def get_cities(db : Session):
    return db.query(City).all()


def get_city_by_id(db : Session, city_id : int):

    city = db.get(City,city_id)

    if not city :
        return None
    
    return city


