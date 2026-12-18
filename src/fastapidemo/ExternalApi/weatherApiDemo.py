from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict
from routers.weather import fetch_weather_data, URL, params

app = FastAPI(root_path="/externalApi", openapi_url="/openapi.json")


class HourlyUnits(BaseModel):
    time: str
    temperature_2m: str


class HourlyData(BaseModel):
    time: list[str]
    temperature_2m: list[float | None]


class WeatherResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    latitude: float
    longitude: float
    generationtime_ms: float | None = None
    utc_offset_seconds: int
    timezone: str
    timezone_abbreviation: str
    elevation: float
    hourly_units: HourlyUnits
    hourly: HourlyData

@app.get("/weather", response_model=WeatherResponse)
async def weatherData():
    resp = await fetch_weather_data(URL, params)

    data = resp
    if data:
        return data 
    else:
        raise HTTPException(status_code=502, detail="No weather data received")