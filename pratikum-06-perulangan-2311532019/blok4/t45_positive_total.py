# Muhammad Fawwaz Wiyoga
# 2311532019

total_2019 = 0

while True:
    number_2019 = int(input("Enter a number: "))

    if number_2019 < 0:
        break

    if number_2019 == 0:
        continue

    print("Positive number:", number_2019)
    total_2019 += number_2019

print("Total:", total_2019)