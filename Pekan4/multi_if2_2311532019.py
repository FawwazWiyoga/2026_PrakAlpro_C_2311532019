total_belanja_2019 = float(input("masukan nilai belanjaan anda:"))
member_2019 = input("apakah anda member ? ")
diskon_2019 = input("apakah kode promo valid")

total_diskon_persen_2019 = 0

if total_diskon_persen_2019 > 10000000:
    total_diskon_persen_2019 += 5

if member_2019 == 'ya':
    total_diskon_persen_2019 += 10

if diskon_2019 == 'ya':
    total_diskon_persen_2019 += 15


total_diskon_2019 = total_belanja_2019 * (total_diskon_persen_2019 / 100)

nominal_bayar_2019 = total_belanja_2019 - total_diskon_2019

print("total belanja anda", total_belanja_2019)
print("total diskona anda", total_diskon_2019)
print("yang anda harus bayar =",nominal_bayar_2019)
