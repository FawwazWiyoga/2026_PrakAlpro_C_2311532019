prices_2019 = [15000, 22000, 8000, 30000]

sale_prices = prices_2019.copy()

for i in range(len(sale_prices)):
    sale_prices[i] = sale_prices[i] - 2000

for i in range(len(prices_2019)):
    prices_2019[i] = prices_2019[i] + 1000

print("Normal:", prices_2019)
print("Sale:", sale_prices)

