from sklearn.ensemble import RandomForestClassifier
import numpy as np

def train_bias_model(X, y):
    model = RandomForestClassifier()
    model.fit(X, y)
    return model

def detect_bias(model, features):
    prediction = model.predict([features])
    if prediction[0] == 1:
        return "Investor shows Overconfidence Bias"
    else:
        return "Investor behaviour is Balanced"