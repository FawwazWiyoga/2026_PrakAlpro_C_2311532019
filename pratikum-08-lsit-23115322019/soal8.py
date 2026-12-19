number_of_rows_2019 = 4
seats_per_row_2019 = 5

# Membuat denah kursi 4 x 5
# Setiap baris merupakan list yang berbeda
seats_2019 = [["."] * seats_per_row_2019 for _2019 in range(number_of_rows_2019)]

seats_taken_2019 = 0

# Pemesanan kursi
while True:

    # Menampilkan denah kursi
    for i_2019 in range(number_of_rows_2019):
        print(f"Row {i_2019 + 1}: {' '.join(seats_2019[i_2019])}")

    # Meminta nomor baris
    row_2019 = int(input("Row (0 to stop): "))

    # Berhenti jika pengguna memasukkan 0
    if row_2019 == 0:
        break

    # Meminta nomor kursi
    seat_2019 = int(input("Seat: "))

    # Validasi nomor baris dan kursi
    if row_2019 < 1 or row_2019 > number_of_rows_2019 or seat_2019 < 1 or seat_2019 > seats_per_row_2019:
        print("Invalid seat.")

    # Memeriksa apakah kursi sudah dipesan
    elif seats_2019[row_2019 - 1][seat_2019 - 1] == "X":
        print("Seat already taken.")

    # Memesan kursi
    else:
        seats_2019[row_2019 - 1][seat_2019 - 1] = "X"
        seats_taken_2019 += 1
        print("Seat booked.")

# Menampilkan jumlah kursi yang dipesan
print("Seats taken:", seats_taken_2019)