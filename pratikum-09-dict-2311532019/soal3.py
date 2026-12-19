rooms_2019 = {
    "IF101": "Lab 1",
    "IF102": "R. 204",
    "IF103": "R. 301"
}

codes_2019 = input("Course codes: ").split()

for code_2019 in codes_2019:
    room_2019 = rooms_2019.get(code_2019.upper())

    if room_2019 is not None:
        print(code_2019, "->", room_2019)
    else:
        print(code_2019, "-> not found")