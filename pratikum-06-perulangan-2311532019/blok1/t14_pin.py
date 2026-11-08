correct_pin = "1234"
attempt = 1
MAX_ATTEMPTS = 3

pin = input("enter pin :")

while pin != correct_pin and attempt < MAX_ATTEMPTS:
    print ("incorect pin")
    attempt += 1

pin = input("enter pin :")

if pin == correct_pin:
    print ("acces granted")
else:
    print ("account locked")
        
    



