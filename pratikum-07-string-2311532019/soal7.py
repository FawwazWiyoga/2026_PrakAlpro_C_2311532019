# Muhammad Fawwaz Wiyoga
# 2311532019

name_2019 = "Muhammad Fawwaz Wiyoga"
nim_2019 = "2311532019"

# Mengambil nama depan
clean_2019 = name_2019.strip()
space_2019 = clean_2019.find(" ")

if space_2019 == -1:
    first_name_2019 = clean_2019
else:
    first_name_2019 = clean_2019[:space_2019]

# Membuat username
username_2019 = first_name_2019.lower() + nim_2019[-3:]

# Mengambil tahun angkatan
intake_2019 = "20" + nim_2019[:2]

# Menampilkan kartu mahasiswa
print("==============================")
print("         STUDENT CARD         ")
print("==============================")
print("Nama       :", name_2019.title())
print("NIM        :", nim_2019)
print("Username   :", username_2019)
print("Intake     :", intake_2019)
print("==============================")
