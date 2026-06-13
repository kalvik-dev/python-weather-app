import requests
import os
from dotenv import load_dotenv

load_dotenv()
# Inorder to use dotenv variables, you need to load dotenv

# api_key='465dd692f6350df0ce63dc2d2cedb036'
api_key=os.getenv('api_key')

if api_key is None:
    print('API key nor found in .env')
    exit()

def check_weather():
    city=input('Enter City:')
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response=requests.get(url,timeout=10)
        if(response.status_code==200):
            return response.json()
        elif(response.status_code==404):
            print('City Not Found')
            return None
        else:
            print('API failed with status code : ',response.status_code)
            return
    except Exception as e:
        print('Error:',e)

def display_weather():
    weather_data=check_weather()
    if weather_data is not None:
        print('==========================')
        print('      WEATHER REPORT')
        print('==========================\n')

        print('City         :', weather_data['name'])
        print('Country      :', weather_data['sys']['country'])
        print('Condition    :', weather_data['weather'][0]['description'].title())
        print('Temperature  :', weather_data['main']['temp'], '°C')
        print('Feels Like   :', weather_data['main']['feels_like'], '°C')
        print('Humidity     :', weather_data['main']['humidity'], '%')
        print('Pressure     :', weather_data['main']['pressure'], 'hPa')
        print('Wind Speed   :', weather_data['wind']['speed'], 'm/s')
        print('Visibility   :', weather_data['visibility'], 'm')

        print('\n==========================')
    else:
        return

display_weather()