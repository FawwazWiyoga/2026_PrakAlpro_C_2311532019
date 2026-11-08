# =========================================================
# Tugas Praktikum Pekan 3 Algoritma dan Pemrograman 2026
# Studi Kasus: Sistem Simulasi Transaksi dan Validasi Akses Toko
# NIM Akhiran: 2019
# =========================================================

print("=== SISTEM TRANSAKSI TOKO ===\n")

# 1. INPUT DATA PELANGGAN DAN TRANSAKSI
nama_2019 = input("Masukkan Nama Pelanggan : ")
status_pelanggan_2019 = input("Masukkan Status Pelanggan (member/nonmember) : ").strip().lower()
total_belanja_2019 = float(input("Masukkan Total Belanja : "))
jumlah_barang_2019 = int(input("Masukkan Jumlah Barang : "))
kode_promo_2019 = input("Masukkan Kode Promo : ").strip().upper()

# 2. OPERATOR PERBANDINGAN & LOGIKA
# Syarat belanja & barang
syarat_belanja_2019 = total_belanja_2019 >= 200000        # Comparison (>=)
syarat_barang_2019 = jumlah_barang_2019 >= 3              # Comparison (>=)
is_member_2019 = status_pelanggan_2019 == "member"        # Comparison (==)

# 3. OPERATOR KEANGGOTAAN (MEMBERSHIP)
daftar_promo_2019 = ["HEMAT10", "HEMAT20", "GRATISONGKIR"]
promo_valid_2019 = kode_promo_2019 in daftar_promo_2019    # Membership (in)
promo_invalid_2019 = kode_promo_2019 not in daftar_promo_2019 # Membership (not in)

# Logika diskon & promo
dapat_diskon_2019 = is_member_2019 and syarat_belanja_2019   # Logical (and)
dapat_promo_2019 = promo_valid_2019 or (syarat_barang_2019 and not is_member_2019) # Logical (or, not)

# 4. OPERATOR ARITMATIKA & PENUGASAN (ASSIGNMENT & AUGMENTED ASSIGNMENT)
persen_diskon_2019 = 0.10 if dapat_diskon_2019 else 0.0
besarnya_diskon_2019 = total_belanja_2019 * persen_diskon_2019  # Aritmatika (*)

total_pembayaran_2019 = total_belanja_2019                  # Penugasan (=)
total_pembayaran_2019 -= besarnya_diskon_2019               # Augmented Assignment (-=)

rata_rata_harga_2019 = total_belanja_2019 / jumlah_barang_2019 # Aritmatika (/)
sisa_pembagian_2019 = jumlah_barang_2019 % 2               # Aritmatika Modulo (%)

# 5. OPERATOR IDENTITAS (IDENTITY)
# Digunakan dua objek yang mereferensikan list promo untuk demo identity operator
ref_promo1_2019 = daftar_promo_2019
ref_promo2_2019 = ["HEMAT10", "HEMAT20", "GRATISONGKIR"]

is_identical_2019 = ref_promo1_2019 is daftar_promo_2019     # True (referensi memori sama)
is_not_identical_2019 = ref_promo2_2019 is not daftar_promo_2019 # True (objek baru di memori)

# 6. OPERATOR BITWISE
# Mask Bitwise:
# 0001 (1) : Member
# 0010 (2) : Belanja >= 200.000
# 0100 (4) : Jumlah Barang >= 3
# 1000 (8) : Kode Promo Valid

bit_member_2019 = 0b0001 if is_member_2019 else 0b0000
bit_belanja_2019 = 0b0010 if syarat_belanja_2019 else 0b0000
bit_barang_2019 = 0b0100 if syarat_barang_2019 else 0b0000
bit_promo_2019 = 0b1000 if promo_valid_2019 else 0b0000

# Bitwise OR (|) untuk gabungkan kondisi
kode_status_2019 = bit_member_2019 | bit_belanja_2019 | bit_barang_2019 | bit_promo_2019

# Bitwise AND (&) untuk cek spesifik
cek_member_2019 = kode_status_2019 & 0b0001
cek_promo_2019 = kode_status_2019 & 0b1000

# Bitwise XOR (^) untuk bandingkan dengan referensi (1011 = 11)
kode_ref_2019 = 0b1011
hasil_xor_2019 = kode_status_2019 ^ kode_ref_2019

# Bitwise Shift Left (<<)
hasil_shift_2019 = kode_status_2019 << 1


# =========================================================
# HASIL OUTPUT PROGRAM
# =========================================================

print("\n=== DATA TRANSAKSI ===")
print(f"Nama Pelanggan       : {nama_2019}")
print(f"Status Pelanggan     : {status_pelanggan_2019}")
print(f"Total Belanja        : Rp{int(total_belanja_2019)}")
print(f"Jumlah Barang        : {jumlah_barang_2019}")
print(f"Kode Promo           : {kode_promo_2019}")

print("\n=== HASIL VALIDASI ===")
print(f"Belanja >= Rp200000        : {syarat_belanja_2019}")
print(f"Jumlah Barang >= 3         : {syarat_barang_2019}")
print(f"Status Member              : {is_member_2019}")
print(f"Kode Promo Tersedia        : {promo_valid_2019}")
print(f"Mendapatkan Diskon         : {dapat_diskon_2019}")
print(f"Mendapatkan Promo          : {dapat_promo_2019}")

print("\n=== HASIL PERHITUNGAN ===")
print(f"Diskon                     : Rp{int(besarnya_diskon_2019)}")
print(f"Total Pembayaran           : Rp{int(total_pembayaran_2019)}")
print(f"Rata-rata Harga Barang     : Rp{rata_rata_harga_2019:.0f}")

print("\n=== HAK AKSES PELANGGAN ===")
print(f"Kode Hak Akses             : {bin(kode_status_2019)[2:].zfill(4)}")
print(f"Member Access              : {cek_member_2019 == 1}")
print(f"Promo Access               : {cek_promo_2019 == 8}")
print(f"Free Shipping Access       : {kode_promo_2019 == 'GRATISONGKIR'}")

print("\n=== OPERASI BITWISE ===")
print("=== Kode Status Transaksi ===")
print("0001 | 0010 | 0100 | 1000")
print(f"Kode Biner   : {bin(kode_status_2019)[2:].zfill(4)}")
print(f"Kode Desimal : {kode_status_2019}")

print("\n=== Pemeriksaan Status ===")
print("Cek Member")
print(f"{bin(kode_status_2019)[2:].zfill(4)} & 0001")
print(f"Hasil Biner   : {bin(cek_member_2019)[2:].zfill(4)}")
print(f"Hasil Desimal : {cek_member_2019}")

print("\nCek Promo")
print(f"{bin(kode_status_2019)[2:].zfill(4)} & 1000")
print(f"Hasil Biner   : {bin(cek_promo_2019)[2:].zfill(4)}")
print(f"Hasil Desimal : {cek_promo_2019}")

print("\n=== Perbandingan Status ===")
print(f"Kode Transaksi : {bin(kode_status_2019)[2:].zfill(4)}")
print(f"Kode Referensi : {bin(kode_ref_2019)[2:].zfill(4)}")
print(f"{bin(kode_status_2019)[2:].zfill(4)} ^ {bin(kode_ref_2019)[2:].zfill(4)}")
print(f"Hasil Biner   : {bin(hasil_xor_2019)[2:].zfill(4)}")
print(f"Hasil Desimal : {hasil_xor_2019}")

print("\n=== Shift ===")
print(f"{bin(kode_status_2019)[2:].zfill(4)} << 1")
print(f"Hasil Biner   : {bin(hasil_shift_2019)[2:]}")
print(f"Hasil Desimal : {hasil_shift_2019}")

print("\n=== SELESAI ===")