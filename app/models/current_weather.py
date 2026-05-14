from sqlalchemy import Column, Integer, String, ForeignKey, Date, DateTime, UniqueConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base


class CurrentWeather(Base):

    __tablename__ = "current_weather"

    id = Column(Integer, primary_key=True, index=True)

    city_id = Column(Integer, ForeignKey("cities.id"), unique=True)

    weather = Column(String, nullable=False)
    temperature = Column(Integer, nullable=False)

    weather_date = Column(Date, nullable=False)
    created_at = Column(DateTime(timezone=True),server_default=func.now())


    city = relationship("City", back_populates="weathers")
