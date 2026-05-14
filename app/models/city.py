from sqlalchemy import Column,String,Integer, Float
from sqlalchemy.orm import relationship
from app.database import Base

class City(Base):
    __tablename__ = "cities"

    id = Column(Integer, primary_key = True, index = True )
    name = Column(String, nullable = False, unique=True)

    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)


    weathers = relationship("CurrentWeather", back_populates="city")
    forecasts = relationship("Forecast", back_populates="city")
