import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

data = pd.read_csv("data/dataset.csv")

X = data[['study_hours', 'sleep_hours', 'phone_usage', 'distractions']]
y = data['productivity']

model = LinearRegression()
model.fit(X, y)

with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained successfully!")
