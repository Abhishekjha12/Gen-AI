# import requests

# # We need coordinates to get weather data
# latitude = 48.85   # Paris latitude
# longitude = 2.35   # Paris longitude

# # Build the API URL with our parameters
# url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# # Make the request
# response = requests.get(url)
# data = response.json()

# print(data["current"]["temperature_2m"])

# temperature = data["current"]["temperature_2m"]

# print(f"Current temperature in Paris: {temperature}°C")


# import requests

# url = "https://api.open-meteo.com/v1/forecast"

# params = {
#     "latitude": 48.85,
#     "longitude": 2.35,
#     "current": "temperature_2m"
# }

# response = requests.get(url, params=params, timeout=10)

# response.raise_for_status()

# data = response.json()

# temperature = data["current"]["temperature_2m"]

# print(f"Current temperature: {temperature}°C")


# import requests

# latitude = 48.85
# longitude = 2.35

# # 1. Weather API

# weather_url = "https://api.open-meteo.com/v1/forecast"

# weather_params = {
#     "latitude": latitude,
#     "longitude": longitude,
#     "current": "temperature_2m"
# }

# weather_response = requests.get(
#     weather_url,
#     params=weather_params,
#     timeout=10
# )

# weather_response.raise_for_status()

# weather_data = weather_response.json()

# # 2. Reverse Geocoding API

# location_url = "https://nominatim.openstreetmap.org/reverse"

# location_params = {
#     "lat": latitude,
#     "lon": longitude,
#     "format": "jsonv2",
#     "zoom": 10,
#     "accept-language": "en"
# }

# headers = {
#     "User-Agent": "AbhishekWeatherLearning/1.0"
# }

# location_response = requests.get(
#     location_url,
#     params=location_params,
#     headers=headers,
#     timeout=10
# )

# location_response.raise_for_status()

# location_data = location_response.json()

# # 3. Extract required information

# location = location_data["display_name"]
# temperature = weather_data["current"]["temperature_2m"]

# # 4. Display combined result

# print(f"Temperature in {location}: {temperature}°C")
# print("Location data © OpenStreetMap contributors")



# Importing Specific Information
# import requests

# def get_weather(latitude, longitude):
#     response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m")
#     data = response.json()
#     return data['current']['temperature_2m']

# # Get temperature for different cities
# paris_temp = get_weather(48.85, 2.35)
# london_temp = get_weather(51.50, -0.12)
# tokyo_temp = get_weather(35.68, 139.69)
# darbhanga_temp = get_weather(26.15216, 85.89707)

# print(f"Paris: {paris_temp}°C")
# print(f"London: {london_temp}°C")
# print(f"Tokyo: {tokyo_temp}°C")
# print(f"darbhanga: {darbhanga_temp}°C")



#Working with the API(Data)

