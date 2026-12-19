# Muhammad Fawwaz Wiyoga
# 2311532019

kalimat_2019 = input("Masukkan kalimat: ")

# Mengubah seluruh huruf menjadi huruf kecil
clean_2019 = kalimat_2019.lower()

# Menghilangkan spasi
clean_2019 = clean_2019.replace(" ", "")

# Memeriksa apakah kalimat merupakan palindrome
if clean_2019 == clean_2019[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")