import csv

# Fixed stock prices (USD)
STOCK_PRICES = {"AAPL": 180, "TSLA": 250, "GOOGL": 140, "MSFT": 410, "AMZN": 175}


def get_portfolio():
    """Ask the user for stock names and quantities."""
    portfolio = {}
    print("Available stocks:", ", ".join(STOCK_PRICES))

    while True:
        name = input("\nStock name (or 'done' to finish): ").strip().upper()
        if name == "DONE":
            break
        if name not in STOCK_PRICES:
            print("Stock not found. Try again.")
            continue

        try:
            quantity = int(input("Quantity: "))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if quantity <= 0:
            print("Quantity must be more than 0.")
            continue

        # Add to the old quantity if the stock was entered before
        portfolio[name] = portfolio.get(name, 0) + quantity

    return portfolio


def show_portfolio(portfolio):
    """Print the table and return the total value."""
    total = 0
    print(f"\n{'Stock':<8}{'Qty':>6}{'Price':>8}{'Value':>10}")
    for name, quantity in portfolio.items():
        price = STOCK_PRICES[name]
        value = price * quantity
        total += value
        print(f"{name:<8}{quantity:>6}{price:>8}{value:>10}")
    print(f"\nTotal investment value: ${total}")
    return total


def save_to_csv(portfolio, total, filename="portfolio.csv"):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Stock", "Quantity", "Price", "Value"])
        for name, quantity in portfolio.items():
            price = STOCK_PRICES[name]
            writer.writerow([name, quantity, price, price * quantity])
        writer.writerow(["TOTAL", "", "", total])
    print(f"Saved to {filename}")


def main():
    portfolio = get_portfolio()
    if not portfolio:
        print("No stocks entered.")
        return

    total = show_portfolio(portfolio)
    if input("\nSave to CSV? (y/n): ").strip().lower() == "y":
        save_to_csv(portfolio, total)


if __name__ == "__main__":
    main()