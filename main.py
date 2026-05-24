import requests
from dotenv import load_dotenv
import os
import smtplib

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")
MY_EMAIL = os.getenv("MY_EMAIL")
MY_PASSWORD = os.getenv("MY_PASSWORD")

BASE_URL = "http://api.weatherapi.com/v1/forecast.json"
CITY_NAME = "Meghalaya"

query_params = {
    "key": API_KEY,
    "q": CITY_NAME,
    "days": 1,
    "aqi": "no",
    "alerts": "no"
}

response = requests.get(url=BASE_URL, params=query_params)

if response.status_code != 200:
    response.raise_for_status()
else:
    data = response.json()
    rain_condition = data['forecast']['forecastday'][0]['day']['daily_will_it_rain']

    if rain_condition:
        message = "Subject:Rain\n\n Carry an Umbrella. It's about to rain"

        connection = smtplib.SMTP("smtp.gmail.com", 587)
        connection.starttls()
        connection.login(MY_EMAIL, MY_PASSWORD)
        connection.sendmail(from_addr=MY_EMAIL, to_addrs="gayenrishav19@gmail.com", msg=message)
        connection.close()
    else:
        pass
        
