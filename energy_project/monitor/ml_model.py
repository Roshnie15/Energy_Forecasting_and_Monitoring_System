import pandas as pd
from sklearn.linear_model import LinearRegression
from .models import Reading

def train_model():
    data = Reading.objects.all().values()
    df = pd.DataFrame(data)

    if len(df) < 5:
        return None

    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df['day'] = df['timestamp'].dt.day

    X = df[['day']]
    y = df['power']

    model = LinearRegression()
    model.fit(X, y)

    return model


def predict_future():
    model = train_model()

    if model is None:
        return {
            "predicted_units": "Not enough data",
            "estimated_bill": "Not enough data"
        }

    future_day = [[30]]
    prediction = model.predict(future_day)

    units = prediction[0] / 1000
    bill = units * 7

    return {
        "predicted_units": round(units, 2),
        "estimated_bill": round(bill, 2)
    }