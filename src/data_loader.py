import pandas as pd

def load_data(path):
    data = pd.read_csv(path)
    data['Date'] = pd.to_datetime(data['Date'])
    return data