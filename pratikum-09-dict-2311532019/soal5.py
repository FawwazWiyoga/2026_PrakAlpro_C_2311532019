n_2019 = int(input())

cash_2019 = {}

for i_2019 in range(n_2019):
    data_2019 = input().split()

    name_2019 = data_2019[0]
    amount_2019 = int(data_2019[1])

    if name_2019 in cash_2019:
        cash_2019[name_2019] += amount_2019
    else:
        cash_2019[name_2019] = amount_2019

total_cash_2019 = 0
top_name_2019 = ""
top_amount_2019 = -1

for name_2019, amount_2019 in cash_2019.items():
    print(f"{name_2019}: {amount_2019}")

    total_cash_2019 += amount_2019

    if amount_2019 > top_amount_2019:
        top_amount_2019 = amount_2019
        top_name_2019 = name_2019

print(f"Total cash: {total_cash_2019}")
print(f"Top contributor: {top_name_2019} ({top_amount_2019})")
