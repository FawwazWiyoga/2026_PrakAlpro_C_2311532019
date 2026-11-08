a1_2019 = input("masukan nilai a1 ( TRUE/FALSE )").strip().lower() == "True"
a2_2019 = input("masukan nilai a2 ( TRUE/FALSE )").strip().lower() == "True"

print ("\n a1",a1_2019)
print (" a2",a2_2019)

konjungsi_and_2019 = a1_2019 and a2_2019
print ("\n konjungsi AND")
print ("a1 and a2",konjungsi_and_2019)

disjungsi_or_2019 = a1_2019 or a2_2019
print ("\n disjungsi OR")
print ("a1 or a2",disjungsi_or_2019)

negasi1_2019 = not a1_2019
print ("\n negasi")
print ("not a1", negasi1_2019)

negasi2_2019 = not a2_2019
print ("not a2", negasi2_2019)

XOR_2019 = a1_2019 != a2_2019
print ("\n xor")
print ("a1 != a2",XOR_2019)

ekuivalen_2019 = a1_2019 == a2_2019
print ("\n ekuivalensi")
print ("a1 == a2")