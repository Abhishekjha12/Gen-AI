# # ============================================================
# # SECTION 1 -----------------------> PARIS WEATHER REPORT
# # ============================================================

# import requests
# from datetime import datetime, timedelta
# import pandas as pd
# import matplotlib.pyplot as plt
# import os


# # Calculate dates ----------------------->

# today = datetime.now()
# week_ago = today - timedelta(days=7)

# start_date = week_ago.strftime("%Y-%m-%d")
# end_date = (today - timedelta(days=1)).strftime("%Y-%m-%d")


# # Fetch API data ----------------------->

# url = f"https://api.open-meteo.com/v1/forecast?latitude=48.85&longitude=2.35&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min&timezone=auto"

# response = requests.get(url, timeout=10)
# response.raise_for_status()

# data = response.json()

# print(data)


# # Extract relevant data ----------------------->

# daily_data = data['daily']

# print(daily_data)


# # Create DataFrame ----------------------->

# df = pd.DataFrame({
#     'date': daily_data['time'],
#     'max_temp': daily_data['temperature_2m_max'],
#     'min_temp': daily_data['temperature_2m_min']
# })

# df['date'] = pd.to_datetime(df['date'])

# df


# # Data inspection and analysis ----------------------->

# df.head()

# df.shape

# df.dtypes

# df.describe()

# df['max_temp'].mean()

# df['max_temp'].max()

# df['min_temp'].min()


# # Data manipulation ----------------------->

# df['avg_temp'] = (df['max_temp'] + df['min_temp']) / 2

# df['temp_range'] = df['max_temp'] - df['min_temp']

# df


# # Create output directory ----------------------->

# os.makedirs('data', exist_ok=True)


# # Data visualization ----------------------->

# plt.figure(figsize=(10, 6))

# plt.plot(df['date'], df['max_temp'], marker='o', label='Max Temp')
# plt.plot(df['date'], df['min_temp'], marker='o', label='Min Temp')
# plt.plot(df['date'], df['avg_temp'], 'g--', label='Midpoint Temp')

# plt.xlabel('Date')
# plt.ylabel('Temperature (°C)')
# plt.title('Paris Weather - Past 7 Days')

# plt.legend()
# plt.grid(True, alpha=0.3)
# plt.xticks(rotation=45)
# plt.tight_layout()

# plt.savefig('data/paris_weather_chart.png')
# plt.show()


# # Save data to CSV ----------------------->

# df.to_csv('data/paris_weather.csv', index=False)

# print("Paris weather report saved successfully!")

















# ============================================================
# SECTION 2 -----------------------> DARBHANGA WEATHER REPORT
# ============================================================

import requests
from datetime import datetime, timedelta
import pandas as pd
import matplotlib.pyplot as plt
import os


# Define location ----------------------->

city = "Darbhanga"

latitude = 26.15

longitude = 85.90


# Calculate dates ----------------------->

today = datetime.now()

week_ago = today - timedelta(days=7)

start_date = week_ago.strftime("%Y-%m-%d")

end_date = (today - timedelta(days=1)).strftime("%Y-%m-%d")

print(start_date)
print(end_date)


# Define API endpoint ----------------------->

url = "https://api.open-meteo.com/v1/forecast"


# Define API parameters ----------------------->

params = {
    "latitude": latitude,
    "longitude": longitude,
    "start_date": start_date,
    "end_date": end_date,
    "daily": "temperature_2m_max,temperature_2m_min",
    "timezone": "auto"
}


# Fetch API data ----------------------->

response = requests.get(url, params=params, timeout=10)

response.raise_for_status()

response.status_code

response.url


# Deserialize JSON response ----------------------->

data = response.json()

data

type(data)


# Extract relevant data ----------------------->

daily_data = data['daily']

daily_data

daily_data['time']

daily_data['temperature_2m_max']

daily_data['temperature_2m_min']


# Create DataFrame ----------------------->

df = pd.DataFrame({
    'date': daily_data['time'],
    'max_temp': daily_data['temperature_2m_max'],
    'min_temp': daily_data['temperature_2m_min']
})

df


# Data type conversion ----------------------->

df.dtypes

df['date'] = pd.to_datetime(df['date'])

df.dtypes


# Data inspection ----------------------->

df.head()

df.tail()

df.shape

df.columns

df.info()

df.describe()


# Data analysis ----------------------->

df['max_temp'].mean()

df['min_temp'].mean()

df['max_temp'].max()

df['min_temp'].min()


# Data manipulation ----------------------->

df['avg_temp'] = (df['max_temp'] + df['min_temp']) / 2

df

df['temp_range'] = df['max_temp'] - df['min_temp']

df


# Create output directory ----------------------->

os.makedirs('data', exist_ok=True)

os.getcwd()

os.listdir('data')


# Data visualization ----------------------->

plt.figure(figsize=(10, 6))

plt.plot(df['date'], df['max_temp'], 'r-o', label='Max Temp')
plt.plot(df['date'], df['min_temp'], 'b-o', label='Min Temp')
plt.plot(df['date'], df['avg_temp'], 'g--', label='Midpoint Temp')

plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title(f'{city} Weather - Past 7 Days')

plt.legend()
plt.grid(True, alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(f'data/{city.lower()}_weather_chart.png')
plt.show()


# Save processed data to CSV ----------------------->

df.to_csv(f'data/{city.lower()}_weather.csv', index=False)

print(f"{city} weather report saved successfully!")


# Retrieve saved CSV data ----------------------->

saved_data = pd.read_csv(f'data/{city.lower()}_weather.csv')

saved_data


# Generate final summary ----------------------->

print(f"City: {city}")
print(f"Highest temperature: {df['max_temp'].max()}°C")
print(f"Lowest temperature: {df['min_temp'].min()}°C")
print(f"Average midpoint temperature: {df['avg_temp'].mean():.1f}°C")