import requests

def get_current_weather(city_name):
    """
    Fetches current Temperature and Humidity for a given city using Open-Meteo.
    Steps:
    1. Geocoding API to get Lat/Lon.
    2. Weather API to get Temp/Humidity.
    """
    try:
        # 1. Geocoding
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1&language=en&format=json"
        geo_response = requests.get(geo_url).json()
        
        if not geo_response.get('results'):
            return None, "City not found."
            
        lat = geo_response['results'][0]['latitude']
        lon = geo_response['results'][0]['longitude']
        name = geo_response['results'][0]['name']
        
        # 2. Weather
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m"
        weather_response = requests.get(weather_url).json()
        
        current = weather_response.get('current', {})
        temp = current.get('temperature_2m')
        humidity = current.get('relative_humidity_2m')
        
        return {
            'city': name,
            'temperature': temp,
            'humidity': humidity
        }, None
        
    except Exception as e:
        return None, str(e)
