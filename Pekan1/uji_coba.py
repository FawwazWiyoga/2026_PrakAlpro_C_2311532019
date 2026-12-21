def sapa(nama):
    return f"Halo, {nama}! Python berjalan dengan baik."

# Uji coba output dan fungsi
print(sapa("Dunia"))

# Uji coba list comprehension dan hitungan sederhana
angka = [1, 2, 3, 4, 5]
kuadrat = [x**2 for x in angka]

print(f"Angka awal : {angka}")
print(f"Kuadrat    : {kuadrat}")
print(f"Total      : {sum(kuadrat)}")
