rooms = {"IF101": "Lab 1", "IF102": "R. 204", "IF103": "R. 301", "IF104": "R. 401","IF105": "R. 501"}
codes = input("Course codes: ").split()
 
for code in codes:
    room = rooms[code]
    print(code, "->", room)
