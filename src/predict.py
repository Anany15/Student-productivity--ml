import pickle

def predict_productivity(study, sleep, phone, distraction):
    with open("model.pkl", "rb") as f:
        model = pickle.load(f)

    prediction = model.predict([[study, sleep, phone, distraction]])
    return round(prediction[0], 2)
