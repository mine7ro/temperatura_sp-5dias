import requests 
import pandas as pd
import matplotlib.pyplot as plt  

#Pega os dados de São Paulo
url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": -23.55,
    "longitude": -46.63,
    "daily": ["temperature_2m_max", "temperature_2m_min", "precipitation_sum"],
    "timezone": "America/Sao_Paulo"
}

response = requests.get(url, params=params)
data = response.json()

# Organiza no DataFrame
df = pd.DataFrame(data["daily"])
df["time"] = pd.to_datetime(df["time"])

print(df.head())

# Gráfico temperatura
plt.figure(figsize=(10,5))
plt.plot(df["time"], df["temperature_2m_max"], label="Temp Máx")
plt.plot(df["time"], df["temperature_2m_min"], label="Temp Mín")
plt.xlabel("Dia")
plt.ylabel("Temperatura (°C)")
plt.title("Temperaturas diárias em São Paulo")
plt.legend()
plt.show()

# Gráfico chuva
plt.figure(figsize=(10,5))
plt.bar(df["time"], df["precipitation_sum"])
plt.xlabel("Dia")
plt.ylabel("Precipitação (mm)")
plt.title("Chuva diária em São Paulo")
plt.show()