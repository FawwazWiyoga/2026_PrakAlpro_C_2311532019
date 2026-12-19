board_2019 = []

for i in range(3):
    row = [0] * 4
    board_2019.append(row)

board_2019[0][1] = 1
board_2019[2][3] = 1

for row in board_2019:
    print(row)