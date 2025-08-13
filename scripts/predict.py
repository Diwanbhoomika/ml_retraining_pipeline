import joblib

def predict(f1, f2, f3):
    model = joblib.load('model/model.pkl')
    prediction = model.predict([[f1, f2, f3]])
    print(f"Prediction for input feature1={f1}, feature2={f2}, feature3={f3}: {prediction[0]:.2f}")
