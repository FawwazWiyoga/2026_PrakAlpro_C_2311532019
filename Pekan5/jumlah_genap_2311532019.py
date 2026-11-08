ulang_2019 = int(input("masukan nilai batas :"))

jumlah = 0 
for i in range (1, ulang_2019+1):
    if i % 2 == 0:
        print (i, end="")
        jumlah = jumlah +i

    if i < ulang_2019:
        print(" + ", end="")

    else:
        print("=", jumlah, end="")

print()
print("jumlah =",jumlah)