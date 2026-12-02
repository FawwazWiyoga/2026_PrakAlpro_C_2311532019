
number_of_rows = 4
seats_per_row = 5

# Membuat denah kursi 4 x 5
# Setiap baris merupakan list yang berbeda
seats = [["."] * seats_per_row for _ in range(number_of_rows)]

seats_taken = 0

# Pemesanan kursi
while True:

    # Menampilkan denah kursi
    for i in range(number_of_rows):
        print(f"Row {i + 1}: {' '.join(seats[i])}")

    # Meminta nomor baris
    row = int(input("Row (0 to stop): "))

    # Berhenti jika pengguna memasukkan 0
    if row == 0:
        break

    # Meminta nomor kursi
    seat = int(input("Seat: "))

    # Validasi nomor baris dan kursi
    if row < 1 or row > number_of_rows or seat < 1 or seat > seats_per_row:
        print("Invalid seat.")

    # Memeriksa apakah kursi sudah dipesan
    elif seats[row - 1][seat - 1] == "X":
        print("Seat already taken.")

    # Memesan kursi
    else:
        seats[row - 1][seat - 1] = "X"
        seats_taken += 1
        print("Seat booked.")

# Menampilkan jumlah kursi yang dipesan
print("Seats taken:", seats_taken)
