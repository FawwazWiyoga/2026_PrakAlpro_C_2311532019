from Pekan3.logika_2311532019 import disjungsi_or_2019
print ("====")
print (" Operator Keanggotaan ")
print ("====")

#input nilai

input_data_2019 = int(input(" masukan berbagai nilai untuk di input dan pisahkan dengan kome"))

# mengubah nilai input menjadi list 

data = [int(angka.strip() for angka in input_data_2019.split(","))]

nilai_dicari = int(input( "masukan nilai yang dicari:"))

#operator in
dicari = nilai_dicari in data
print ("operator keanggotaan in")

#operator not in
tidak_dicari = nilai_dicari not in data
print ("operator keanggotaan Not In")
print (nilai_dicari, "not_in", data )

print ( "====")
print ( " operator identitas")
print ( "====")


print ( "====")
print ( "operator  bitwise")
print ( "====")

angka1_2019 = int(input("masukan nilai angka 1"))
angka2_2019 = int(input("masukan nilai angka 2"))

# mencetak nilai decimal dan biner

print ("decimal angka 1 :",angka1_2019,"biner angka1:",bin(angka1_2019) )
print ("deccimal angka 2",angka2_2019,"biner angka2", bin(angka2_2019))

#operasi bitwise and

and_2019 = angka1_2019 & angka2_2019
print ("bitwise and")
print (angka1_2019, "&", angka2_2019, "=", and_2019)
print ( "biner", bin(and_2019))
print ( "format binner", format(and_2019), "08b")


#operasi bitwise or

disjungsi_or_2019 = angka1_2019 / angka2_2019
print("bitwise or")
print(angka1_2019, "atau", angka2_2019, "=", disjungsi_or_2019)

#bitwise XOR

XOR_2019 = angka1_2019 ^ angka2_2019
print("bitwise XOR")
print(angka1_2019, "XOR", angka2_2019, "=", XOR_2019)
print("biner", bin(XOR_2019))
print("format biner", format(XOR_2019,"08b"))


#bitwise NOT

NOT_2019 = ~angka1_2019
print ("bitwise not")
print(angka1_2019, "not", "=", NOT_2019)
print("biner", bin(NOT_2019))
print("format biner", format(NOT_2019, "08b"))

#bitwise geser kiri

jumlah_geser_2019 = int(input("masukan jumlah geser"))

geser_kiri_2019 = angka1_2019 << jumlah_geser_2019
print("bitwise geser kiri")
print(angka1_2019,"<<",jumlah_geser_2019,"=", geser_kiri_2019)
print("biner:", bin(geser_kiri_2019))
print("format biner", format(geser_kiri_2019,"08b"))

#bitwise geser kanan

geser_kanan_2019 = angka1_2019 >> jumlah_geser_2019
print("bitwise geser kanan")
print(angka1_2019, ">>", jumlah_geser_2019, "=", geser_kanan_2019)
print("biner", bin(geser_kanan_2019))
print("format biner", format(geser_kanan_2019,"08b"))