import matplotlib.pyplot as plt

def plot_prices(data):

    plt.figure(figsize=(8,5))

    for col in data.columns[1:]:
        plt.plot(data['Date'], data[col], label=col)

    plt.legend()
    plt.title("Stock Price Trends")
    plt.xlabel("Date")
    plt.ylabel("Price")

    plt.show()