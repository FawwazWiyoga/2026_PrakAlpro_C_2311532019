# Muhammad Fawwaz Wiyoga
# 2311532019

correct_pin_2019 = "1234"
attempt_2019 = 1
MAX_ATTEMPTS_2019 = 3

pin_2019 = input("Enter PIN: ")

while pin_2019 != correct_pin_2019 and attempt_2019 < MAX_ATTEMPTS_2019:
    print("Incorrect PIN.")
    attempt_2019 += 1
    pin_2019 = input("Enter PIN: ")

if pin_2019 == correct_pin_2019:
    print("Access granted")
else:
    print("Account locked")