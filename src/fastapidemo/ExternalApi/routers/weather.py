import pandas as pd
import httpx
import asyncio
URL = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 60.16664,
    "longitude": 24.94354,
    "hourly": "temperature_2m"
}


async def fetch_weather_data(URL: str, params: dict):
    try:

        async with httpx.AsyncClient() as client:
            response = await client.get(URL, params=params)
            response.raise_for_status()
            return response.json()
    except Exception as e:
        print(f"Exception: {e}")
        return None


'''
- Just some testing

data = asyncio.run(fetch_weather_data(URL, params))

if data:
    print(data['hourly']['time'] )
    print(data['hourly']['temperature_2m'])


time_stamps = data['hourly']['time']
temperatures = data['hourly']['temperature_2m']

df = pd.DataFrame(data['hourly'])

print(df.head(10))
'''