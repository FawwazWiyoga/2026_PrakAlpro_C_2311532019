# Muhammad Fawwaz Wiyoga
# 2311532019

username = input("Username: ")

if len(username) < 5:
    print("invalid: minimal 5 karakter")
elif not username.isalnum():
    print("invalid: hanya huruf dan digit")
elif not username[0].isalpha():
    print("invalid: harus mulai dengan huruf ")
else:
    print("valid")



nim = input("Nim: ")

if len(nim) == 10 and nim.isdigit():
    print(f"invalid : intake year 20{nim[:2]}")
else:
    print("Invalid NIM")