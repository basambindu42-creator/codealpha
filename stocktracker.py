# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 258,
    "MSFT": 320,
    "GOOGL": 135
}

total_investment = 0
investment_details = []

print("Simple Stock Tracker")
print("Available stocks:", ", ".join(stock_prices.keys()))
print("Type 'done' to finish input.\n")

while True:
    stock_name = input("Enter stock name: ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not found. Try again.\n")
        continue

    quantity = int(input("Enter quantity: "))

    price = stock_prices[stock_name]
    value = price * quantity

    total_investment += value
    investment_details.append((stock_name, quantity, price, value))

    print(f"Added {quantity} shares of {stock_name} worth ${value}\n")

# Display results
print("\nInvestment Summary")
print("------------------")

for stock, qty, price, value in investment_details:
    print(f"{stock} | Quantity: {qty} | Price: ${price} | Value: ${value}")

print(f"\nTotal Investment Value: ${total_investment}")

# Optional: Save to file
save = input("\nDo you want to save the result? (yes/no): ").lower()

if save == "yes":
    file_type = input("Save as txt or csv?: ").lower()

    if file_type == "txt":
        with open("investment.txt", "w") as file:
            for stock, qty, price, value in investment_details:
                file.write(f"{stock}, {qty}, {price}, {value}\n")
            file.write(f"\nTotal Investment: ${total_investment}")

        print("Saved to investment.txt")

    elif file_type == "csv":
        with open("investment.csv", "w") as file:
            file.write("Stock,Quantity,Price,Value\n")
            for stock, qty, price, value in investment_details:
                file.write(f"{stock},{qty},{price},{value}\n")
            file.write(f"Total,,,${total_investment}")

        print("Saved to investment.csv")

    else:
        print("Invalid file type. Data not saved.")

print("\nThank you for using the Stock Tracker!")
