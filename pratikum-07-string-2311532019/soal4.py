# Muhammad Fawwaz Wiyoga
# 2311532019

phone = "08123456789"
masked = phone[:4] + "*" * 4 + phone[-3:]
print(masked)

Nim = "081234567890"
masked = Nim[:4] + ("*" * len(Nim[4:-3])) + Nim[-3:]
print(Nim)
print(masked) 

Nim = "08123456789"
masked = Nim[:4] + ("*" * len(Nim[4:-3])) + Nim[-3:]
print(Nim)
print(masked) 

Nim = "0812345678"
masked = Nim[:4] + ("*" * len(Nim[4:-3])) + Nim[-3:]
print(Nim)
print(masked) 

Nim = "082311532019" 
masked = Nim[:4] + ("*" * len(Nim[4:-3])) + Nim[-3:]
print(Nim)
print(masked) 


