# === SISTEM REGISTRASI PRAKTIKAN ALPRO 2026 ===
nama_2019 = input("Masukkan Nama Mahasiswa : ")
jk_2019 = input("Masukkan Jenis Kelamin (L/P): ")
umur_input_2019 = input("Masukkan Umur           : ")
skor_input_2019 = input("Masukkan Skor Tes Awal  : ")

# Konversi Tipe Data
umur = int(umur_input_2019)
skor = float(skor_input_2019)

# Variabel Tambahan (Alamat, ID Token, dan Batas Minimum)
alamat_2019 = "Jl. Kampus Unand,\nKecamatan Pauh,\nKota Padang"
id_token_2019 = complex(100, 3)  # Menghasilkan (100+3j)
batas_minimum_2019 = 75.0
is_lulus_2019 = skor >= batas_minimum_2019  # Menghasilkan boolean True/False

# === DATA PRAKTIKAN & HASIL PEMERIKSAAN ===
print("\n=== DATA PRAKTIKAN & HASIL PEMERIKSAAN ===")
print(f"Nama Mahasiswa : {nama_2019} | Tipe: {type(nama_2019)}")
print(f"Jenis Kelamin  : {jk_2019} | Tipe: {type(jk_2019)}")
print("Alamat Domisili:")
print(f"{alamat_2019} | Tipe: {type(alamat_2019)}")
print(f"Umur           : {umur} tahun | Tipe: {type(umur)}")
print(f"Skor Tes Awal  : {skor} | Tipe: {type(skor)}")
print(f"ID Token Sinyal: {id_token_2019} | Tipe: {type(id_token_2019)}")

# === STATUS KELULUSAN PRAKTIKUM ===
print("\n=== STATUS KELULUSAN PRAKTIKUM ===")
print(f"Batas Minimum Nilai: {batas_minimum_2019}")
print(f"Apakah Dinyatakan Lulus?: {is_lulus_2019} | Tipe: {type(is_lulus_2019)}")