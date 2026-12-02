tinggi_2019 = int(input("masukan nilai tinggi pola bilangan genap :"))

if tinggi_2019 % 2 != 0:
    print("nilai harus genap")
else: 
    a = tinggi_2019 
    c = a
    lebar = (2 * tinggi_2019) - 2

    for i in range (1, tinggi_2019 + 1):
        b = c + 1

        for j in range(1, tinggi_2019 + 1):
            b = c + 1

            for j in range(1, lebar +1):

                if i == 1 or i == tinggi_2019:
                    if j == 1 or j == lebar:
                        print("o", end="")
                    else:
                        print("=",end="")

    else:
        if j == 1 or j == lebar:
            print("|", end="")
        else:
            if j == c:
                print("<", end="")
            elif  j == b:
                print(">", end ="")
            elif j == (lebar - c):
                print("<", end ="")
            elif j == (lebar - b):
                print(">", end ="")
            else:
                print("", end="")
        
        print()

        
        
