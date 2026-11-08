tinggi_2019 = int(input("masukan nilai tinggi:"))

for i in range(1, tinggi_2019 + 1):
    spasi_2019 = " " * (tinggi_2019 - i)
    bintang_2019 = "* " * i
    print(spasi_2019 + bintang_2019)