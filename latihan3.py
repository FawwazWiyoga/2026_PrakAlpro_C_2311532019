# ==========================================
# PROGRAM HITUNG NILAI & PREDIKSI KELULUSAN
# ==========================================

# 1. Input Nilai Mahasiswa
nama = input("Masukkan nama mahasiswa: ")
nilai_tugas = int(input("Masukkan nilai tugas: "))
nilai_uts = int(input("Masukkan nilai UTS: "))
nilai_uas = int(input("Masukkan nilai UAS: "))

# 2. Hitung Nilai Akhir (Tugas 20%, UTS 30%, UAS 50%)
# HINT: Ada kesalahan perhitungan di baris ini
nilai_akhir = nilai_tugas * 0.20 + nilai_uts * 0.30 + nilai_uas * 0.50

print("\n--- HASIL KELULUSAN ---")
print("Nama Mahasiswa: " + nama)
print("Nilai Akhir: ",nilai_akhir)

# 3. Cek Status Kelulusan (Kriteria: Nilai Akhir minimal 65)
if nilai_akhir >= 65:
    status = "LULUS"
else:
    status = "TIDAK LULUS"

print(f"Status: {nama} dinyatakan {status}")