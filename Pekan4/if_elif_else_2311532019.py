umur_2019 = input(int("masukan umur anda:"))
sim_2019 = input("apakah anda mempunyai sim ?")

if umur_2019 >= 17 and sim_2019 == 'y':
    print ("selamat anda boleh membawa motor")
elif umur_2019 >= 17 and sim_2019 != 'y':
    print ("urus sim anda")
elif umur_2019 <= 17 and sim_2019 == 'y':
    print("dari mana sim anda")

else:
    print (" anda tidak boleh membawa motor")