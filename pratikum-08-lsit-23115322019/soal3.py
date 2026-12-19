temperatures_2019 = [-3, -1, -5, -2, -4, -1, -6]
highest_2019 = temperatures_2019[0]
lowest_2019 = temperatures_2019[0]

for i in range(1, len(temperatures_2019)):
    if temperatures_2019[i] > highest_2019:
        highest_2019 = temperatures_2019[i]
    if temperatures_2019[i] < lowest_2019:
        lowest_2019 = temperatures_2019[i]

print("Highest:", highest_2019)
print("Lowest:", lowest_2019)