stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 400
}

# Store user's stocks
portfolio = {}

# Ask user for multiple stocks
while True:

    stock_name = input("\nEnter stock symbol (or DONE to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not available. Try again.")
        continue

    try:
        quantity = int(input("Enter quantity of shares: "))

    except ValueError:
        print("Invalid quantity. Please enter a number.")
        continue

    if quantity <= 0:
        print("Quantity must be greater than zero.")
        continue

    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
    
# Check if portfolio is empty
if not portfolio:
    print("No stocks were added to your portfolio.")

else:
    # Calculate total investment
    total_investment = 0

    # Create an empty list for report details
    report = []

    report.append("STOCK PORTFOLIO REPORT")
    report.append("----------------------")

    for stock_name, quantity in portfolio.items():

        price = stock_prices[stock_name]

        investment = price * quantity

        total_investment += investment

        report.append(
            f"{stock_name} - {quantity} shares - ${investment}"
        )
    # Add total investment
    report.append("----------------------")
    report.append(f"Total Investment: ${total_investment}")

    # Display report
    for line in report:
        print(line)

    # Save report
    with open("portfolio.txt", "w") as file:

        for line in report:
            file.write(line + "\n")

    print("\nPortfolio successfully saved to portfolio.txt!")