from sqlalchemy import Column, Integer, String, ForeignKey, Date, DateTime, UniqueConstraint
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base


class Forecast(Base):
    __tablename__ = "forecasts"

    id = Column(Integer, primary_key=True, index=True)

    city_id = Column(Integer, ForeignKey("cities.id"))

    weather = Column(String, nullable=False)
    temperature = Column(Integer, nullable=False)

    created_at = Column(DateTime(timezone=True),server_default=func.now())
    forecast_date = Column(Date, nullable=False)
    day = Column(String, nullable=False)

    __table_args__ = (
        UniqueConstraint(
            "city_id",
            "forecast_date",
            name="uq_city_forecast_date"
        ),
    )

    city = relationship("City", back_populates="forecasts")