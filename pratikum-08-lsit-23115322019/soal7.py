menus = ["Nasi Goreng", "Mie Ayam", "Soto"]
number_of_days = 3
sales = []
# Write your code below
# Input data menggunakan nested loop
for day in range(number_of_days):
    daily_sales = []

    for menu in menus:
        quantity = int(input(f"Day {day + 1}, {menu}: "))
        daily_sales.append(quantity)

    sales.append(daily_sales)

# Total porsi setiap hari (traversal per baris)
print("\nTotal per day:")

for i in range(number_of_days):
    daily_total = 0

    for quantity in sales[i]:
        daily_total += quantity

    print(f"Day {i + 1}: {daily_total}")

# Total porsi setiap menu (traversal per kolom)
menu_totals = []

for j in range(len(menus)):
    menu_total = 0

    for i in range(number_of_days):
        menu_total += sales[i][j]

    menu_totals.append((menus[j], menu_total))

print("\nTotal per menu:", menu_totals)

# Mencari menu terlaris
best_name = ""
best_total = -1

for name, total in menu_totals:
    if total > best_total:
        best_name = name
        best_total = total

print(f"\nBest seller: {best_name} ({best_total})")
