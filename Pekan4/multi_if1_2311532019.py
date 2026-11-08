umur_2019 = input(int("mausukan umur anda :"))
sim_2019 = input("apakah anda sudah mempunyai sim y/n")[0]

if umur_2019 > 17 and sim_2019 == 'y':
    print ("anda sudah cukup umur untuk mengendarai motor")

if umur_2019 == 17 and sim_2019 != 'y':
    print ("and cukup umur membawa motor tetapi tidak punya sim")

if umur_2019 < 17 and sim_2019 == 'y':
    print ("anda tidak cukup umur membawa motor tapi kenapa memiliki sim")

if umur_2019 < 17 and sim_2019 != 'y':
    print ("and tidak boleh membawa motor")