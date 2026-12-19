# Muhammad Fawwaz Wiyoga
# 2311532019

username_2019 = input("Username: ")

if len(username_2019) < 5:
    print("Invalid: at least 5 characters")
elif not username_2019.isalnum():
    print("Invalid: letters and digits only")
elif not username_2019[0].isalpha():
    print("Invalid: must start with a letter")
else:
    print("Valid")


nim_2019 = input("NIM: ")

if len(nim_2019) == 10 and nim_2019.isdigit():
    print(f"Valid, intake year 20{nim_2019[:2]}")
else:
    print("Invalid NIM")