STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 420,
    "GOOGL": 150,
    "AMZN": 190
}

def track_portfolio():
    print("\nStock Portfolio Tracker")
    print("Sample stock prices:")
    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol}: ${price:.2f}")

    portfolio = {}
    print("\nEnter stock symbols and quantities. Press Enter to finish.")

    while True:
        symbol = input("\nStock symbol: ").strip().upper()
        if symbol == "":
            break
        if symbol not in STOCK_PRICES:
            print("Symbol not found. Choose one from the list.")
            continue

        try:
            quantity = int(input(f"How many shares of {symbol}? "))
            if quantity <= 0:
                print("Enter a positive whole number.")
                continue
        except ValueError:
            print("Please enter a valid whole number.")
            continue

        portfolio[symbol] = portfolio.get(symbol, 0) + quantity

    if not portfolio:
        print("No stocks were entered.")
        return

    total_value = 0
    print("\nYour Portfolio")
    print("-" * 40)
    for symbol, quantity in portfolio.items():
        value = STOCK_PRICES[symbol] * quantity
        total_value += value
        print(f"{symbol}: {quantity} x ${STOCK_PRICES[symbol]:.2f} = ${value:.2f}")

    print("-" * 40)
    print(f"Total investment value: ${total_value:.2f}")

    save = input("Save summary to portfolio.txt? (y/n): ").strip().lower()
    if save == "y":
        with open("portfolio.txt", "w", encoding="utf-8") as file:
            file.write("Stock Portfolio Summary\n")
            for symbol, quantity in portfolio.items():
                value = STOCK_PRICES[symbol] * quantity
                file.write(f"{symbol}: {quantity} share(s) = ${value:.2f}\n")
            file.write(f"Total investment value: ${total_value:.2f}\n")
        print("Summary saved to portfolio.txt.")

if __name__ == "__main__":
    track_portfolio()
