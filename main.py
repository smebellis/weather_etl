import os

import pandas as pd
import requests
from dotenv import load_dotenv
from pandas.io import sql
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import SQLAlchemyError
from typing import Union

from WeatherData import Base, WeatherData

load_dotenv()

token = os.getenv(key="TOKEN")
stationid = os.getenv(key="STATIONID")

base_url = "https://swd.weatherflow.com/swd/rest/"

url = base_url + f"observations/station/{stationid}?token={token}"

# Create SqlAlchemy Engine for postgres
engine = create_engine(
    "postgresql+psycopg2://root:root@192.168.7.138/observations", echo=True
)


def get_weather_data(url: str) -> Union[dict, str]:
    try:
        response = requests.get(url=url)
        if response.status_code == 200:
            return response.json()
        elif response.status_code >= 400 and response.status_code < 600:
            return {"error": "Server Error", "Status Code": response.status_code}
        else:
            return {
                "error": "Unexpected status code",
                "status_code": response.status_code,
            }
    except requests.exceptions.Timeout as errt:
        return "Request timed out"
    except requests.exceptions.RequestException as err:
        return "OOps: Something Else"


def convert_response_to_dataframe(response: dict) -> pd.DataFrame:
    """I want to take a response as input and then convert it to a dataframe"""
    # Create Dataframe
    return pd.DataFrame([response])


def flatten_dataframe(response: dict) -> pd.DataFrame:
    """Take a nested df as input, normalize the datafram in sections, then concatenating them into one flattented df"""

    df_step = pd.json_normalize(response, record_path="obs")

    return df_step


def merge_dataframe(df_main: pd.DataFrame, df_step: pd.DataFrame) -> pd.DataFrame:
    """Provide two dataframes as input, one that is the main dataframe then a subset dataframe to merge all together and drop the unused columns"""

    return pd.concat([df_main, df_step], axis=1).drop(
        ["obs", "status", "outdoor_keys", "station_units"], axis=1
    )


def main():

    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()

    response = get_weather_data(url)
    assert isinstance(response, dict)

    df_main = convert_response_to_dataframe(response)
    assert isinstance(df_main, pd.DataFrame)

    df_step = flatten_dataframe(response)
    assert isinstance(df_step, pd.DataFrame)

    df_merge = merge_dataframe(df_main, df_step)
    assert isinstance(df_merge, pd.DataFrame)

    # Convert timestamp column to datetime
    df_merge["timestamp"] = pd.to_datetime(df_merge["timestamp"], unit="s")

    try:

        entries = [WeatherData(**row) for row in df_merge.to_dict(orient="records")]

        session.add_all(entries)

        session.commit()

        print(f"Successfully inserted {len(entries)} rows")

    except SQLAlchemyError as e:
        session.rollback()
        print("Database error during insert")
        print(e.__class__.__name__, str(e))
    except Exception as e:
        session.rollback()
        print("Unexpected error:")
        print(e.__class__.__name__, str(e))
    finally:

        session.close()


if __name__ == "__main__":
    main()
