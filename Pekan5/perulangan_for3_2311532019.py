ulang_2019 = int(input("masukan nilai perulangan"))

jumlah=0

for i in range (ulang_2019):
    print (i,end="")
    jumlah = jumlah +i

    if i < ulang_2019:
        print ("+",end="")

    else:
        print ("=", jumlah)

print()
print("jumlah",jumlah)
