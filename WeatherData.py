from sqlalchemy import create_engine, text
from sqlalchemy import Column, Integer, Float, String, Boolean, DateTime
from geoalchemy2 import Geometry
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class WeatherData(Base):

    __tablename__ = "observations"

    id = Column(Integer, primary_key=True)
    elevation = Column(Float)
    is_public = Column(Integer)
    latitude = Column(Geometry("POINT"))
    longitude = Column(Geometry("POINT"))
    public_name = Column(String)
    station_id = Column(Integer)
    station_name = Column(String)
    timezone = Column(String)
    air_density = Column(Float)
    air_temperature = Column(Float)
    barometric_pressure = Column(Float)
    brightness = Column(Integer)
    delta_t = Column(Float)
    dew_point = Column(Float)
    feels_like = Column(Float)
    heat_index = Column(Float)
    lightning_strike_count = Column(Integer)
    lightning_strike_count_last_1hr = Column(Integer)
    lightning_strike_count_last_3hr = Column(Integer)
    lightning_strike_last_distance = Column(Integer)
    lightning_strike_last_epoch = Column(Integer)
    precip = Column(Float)
    precip_accum_last_1hr = Column(Float)
    precip_accum_local_day = Column(Float)
    precip_accum_local_day_final = Column(Float)
    precip_accum_local_yesterday = Column(Float)
    precip_accum_local_yesterday_final = Column(Float)
    precip_analysis_type_yesterday = Column(Integer)
    precip_minutes_local_day = Column(Integer)
    precip_minutes_local_yesterday = Column(Integer)
    precip_minutes_local_yesterday_final = Column(Integer)
    pressure_trend = Column(String)
    relative_humidity = Column(Integer)
    sea_level_pressure = Column(Float)
    solar_radiation = Column(Integer)
    station_pressure = Column(Float)
    timestamp = Column(DateTime)
    uv = Column(Float)
    wet_bulb_globe_temperature = Column(Float)
    wet_bulb_temperature = Column(Float)
    wind_avg = Column(Float)
    wind_chill = Column(Float)
    wind_direction = Column(Integer)
    wind_gust = Column(Float)
    wind_lull = Column(Float)
