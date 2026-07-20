# Dictionary containing stock names and their prices
stockPrices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

# Display available stocks
print("===== STOCK PORTFOLIO TRACKER =====")
print("Available stocks:")
print("AAPL = $180")
print("TSLA = $250")
print("GOOGL = $140")
print("MSFT = $420")
print("AMZN = $190")

# Take stock name from the user
stockName = input("Enter stock name: ")

# Convert input into capital letters
stockName = stockName.upper()

# Take stock quantity from the user
stockQuantity = int(input("Enter stock quantity: "))

# Initially, stock price is zero
stockPrice = 0

# Check which stock the user selected
if stockName == "AAPL":
    stockPrice = stockPrices["AAPL"]

elif stockName == "TSLA":
    stockPrice = stockPrices["TSLA"]

elif stockName == "GOOGL":
    stockPrice = stockPrices["GOOGL"]

elif stockName == "MSFT":
    stockPrice = stockPrices["MSFT"]

elif stockName == "AMZN":
    stockPrice = stockPrices["AMZN"]

else:
    print("Stock is not available.")

# Calculate only if a valid stock was selected
if stockPrice > 0:

    # Multiply one stock's price by its quantity
    totalInvestment = stockPrice * stockQuantity

    # Display investment details
    print("Stock name:", stockName)
    print("Price of one stock: $", stockPrice)
    print("Stock quantity:", stockQuantity)
    print("Total investment: $", totalInvestment)