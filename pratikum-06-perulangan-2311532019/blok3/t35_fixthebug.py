# Expected output: 3 rows, each row has 4 stars. 
for row in range(4, 0, -1): 
    for column in range(row): 
        print("*", end=" ") 
    print()