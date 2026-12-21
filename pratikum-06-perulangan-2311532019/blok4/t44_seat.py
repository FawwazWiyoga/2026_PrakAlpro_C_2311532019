# Muhammad Fawwaz Wiyoga
# 2311532019

blocked_seat_2019 = int(input("Enter blocked seat: "))

for row_2019 in range(1, 4):
    print("Row", row_2019, end=": ")

    for seat_2019 in range(1, 6):
        if seat_2019 == blocked_seat_2019:
            break

        print(seat_2019, end=" ")

    print()