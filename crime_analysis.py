import pandas as pd

df = pd.read_csv("data/crimes.csv", nrows=100000)

print("Dataset loaded successfully")
print(df.head())
df['Date'] = pd.to_datetime(df['Date'])

df['Hour'] = df['Date'].dt.hour
df['Day'] = df['Date'].dt.dayofweek
df['Month'] = df['Date'].dt.month

print(df[['Date','Hour','Day','Month']].head())
import matplotlib.pyplot as plt

crime_by_hour = df.groupby("Hour").size()

crime_by_hour.plot(kind="bar")
plt.title("Crime Distribution by Hour")
plt.xlabel("Hour of Day")
plt.ylabel("Number of Crimes")

plt.show()
print(crime_by_hour)
import folium
from folium.plugins import HeatMap
df = df.dropna(subset=["Latitude", "Longitude"])

# Center map roughly on Chicago
m = folium.Map(location=[41.8781, -87.6298], zoom_start=11)

# Use latitude & longitude for heatmap
heat_data = df[['Latitude', 'Longitude']].values.tolist()

HeatMap(heat_data).add_to(m)

m.save("crime_heatmap.html")

print("Heatmap saved as crime_heatmap.html")
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# Create a simple target (crime occurrence)
df['Crime'] = 1

features = df[['Latitude','Longitude','Hour','Day','Month']]
target = df['Crime']

X_train, X_test, y_train, y_test = train_test_split(features, target, test_size=0.2)

model = RandomForestClassifier()
model.fit(X_train, y_train)

print("Model trained successfully")
# Example prediction
sample = [[41.8781, -87.6298, 22, 5, 3]]  # lat, lon, hour, day, month
prediction = model.predict(sample)

print("Sample crime prediction:", prediction)