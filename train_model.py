import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
import pickle

df = pd.read_csv('fingerprint.csv')

weapon_encoder = LabelEncoder()
location_encoder = LabelEncoder()
time_encoder = LabelEncoder()
finger_encoder = LabelEncoder()
crime_encoder = LabelEncoder()

df['weapon'] = weapon_encoder.fit_transform(df['weapon'])
df['location'] = location_encoder.fit_transform(df['location'])
df['time'] = time_encoder.fit_transform(df['time'])
df['fingerprint'] = finger_encoder.fit_transform(df['fingerprint'])
df['crime_type'] = crime_encoder.fit_transform(df['crime_type'])

x = df.drop("crime_type", axis=1)
y = df["crime_type"]

model = DecisionTreeClassifier()
model.fit(x, y)

# ✅ Save everything properly
pickle.dump(model, open('crime_model.pkl', 'wb'))
pickle.dump(weapon_encoder, open('weapon_encoder.pkl', 'wb'))
pickle.dump(location_encoder, open('location_encoder.pkl', 'wb'))
pickle.dump(time_encoder, open('time_encoder.pkl', 'wb'))
pickle.dump(finger_encoder, open('finger_encoder.pkl', 'wb'))
pickle.dump(crime_encoder, open('crime_encoder.pkl', 'wb'))

print("Model and encoders saved successfully.")