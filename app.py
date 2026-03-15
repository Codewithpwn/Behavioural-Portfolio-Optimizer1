from src.data_loader import load_data
from src.portfolio_optimizer import optimize_portfolio
from src.recommendation_system import recommend_action
from src.visualization import plot_prices
from src.bias_detection import train_bias_model, detect_bias

import numpy as np

# Load data
data = load_data("data/sample_market_data.csv")

returns = data.iloc[:,1:].pct_change().dropna().values

weights, portfolio_return, portfolio_risk = optimize_portfolio(returns)

print("Optimal Portfolio Weights:", weights)
print("Expected Return:", portfolio_return)
print("Portfolio Risk:", portfolio_risk)

# Fake bias training data
X = np.array([[1,0],[0,1],[1,1],[0,0]])
y = np.array([1,0,1,0])

model = train_bias_model(X,y)

bias = detect_bias(model,[1,0])

print("Bias Detection:", bias)

recommendation = recommend_action(portfolio_risk,bias)

print("Recommendation:", recommendation)

plot_prices(data)