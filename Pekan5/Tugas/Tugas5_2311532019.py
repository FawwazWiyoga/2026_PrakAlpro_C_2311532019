# =========================================================
# Tugas Praktikum Pekan 4 Algoritma dan Pemrograman 2026
# Studi Kasus: Sistem Loket Terpadu & Audit Transaksi Wahana
# NIM Akhiran: 2019
# =========================================================

import sys

print("=== SISTEM LOKET ALPRO ADVENTURE PARK ===")

# 1. INPUT DATA PENGUNJUNG
nama_2019 = input("Masukkan Nama Pengunjung         : ")
umur_2019 = int(input("Input umur anda                  : "))
sim_input_2019 = input("Apakah Anda Sudah Punya SIM C (y/t): ").strip().lower()
sim_2019 = sim_input_2019[0] if sim_input_2019 else 't'

# Menampilkan Pilihan Paket Wahana
print("\nPilihan Paket Wahana (1-5):")
print("  1. Safari Rimba         (Rp 50,000)")
print("  2. Arung Jeram          (Rp 75,000)")
print("  3. Motor ATV Ekstrim    (Rp 120,000)")
print("  4. Roller Coaster Kilat (Rp 100,000)")
print("  5. All-Access VIP       (Rp 220,000)")

paket_2019 = int(input("Masukkan nomor paket (1-5)      : "))
jumlah_tiket_2019 = int(input("Masukkan jumlah tiket            : "))

# (1) IF TUNGGAL: Validasi kelogisan kuota tiket
if jumlah_tiket_2019 <= 0:
    print("\n[PERINGATAN] Kuota tiket tidak valid! Transaksi dibatalkan.")
    sys.exit()

is_member_2019 = input("Apakah Anda member? (y/t)        : ").strip().lower()
kode_promo_valid_2019 = input("Apakah kode promo valid? (y/t)  : ").strip().lower()

# 2. PEMILIHAN WAHANA MENGGUNAKAN MATCH-CASE
match paket_2019:
    case 1:
        nama_wahana_2019 = "Wahana Safari Rimba"
        harga_satuan_2019 = 50000
    case 2:
        nama_wahana_2019 = "Wahana Arung Jeram"
        harga_satuan_2019 = 75000
    case 3:
        nama_wahana_2019 = "Wahana Motor ATV Ekstrim"
        harga_satuan_2019 = 120000
    case 4:
        nama_wahana_2019 = "Wahana Roller Coaster Kilat"
        harga_satuan_2019 = 100000
    case 5:
        nama_wahana_2019 = "Wahana All-Access VIP"
        harga_satuan_2019 = 220000
    case _:
        print("\nPaket wahana tidak valid!")
        sys.exit()

# 3. VALIDASI IZIN KENDALI WAHANA (IF - ELIF - ELSE & OPERATOR LOGIKA)
print("\n--- KELAYAKAN PENGENDARA WAHANA ---")
if paket_2019 == 3 and umur_2019 >= 17 and sim_2019 == 'y':
    status_akses_2019 = "Anda sudah dewasa dan boleh mengendarai ATV sendiri."
elif paket_2019 == 3 and umur_2019 >= 17 and sim_2019 != 'y':
    status_akses_2019 = "Anda sudah dewasa tetapi tidak boleh bawa motor ATV (wajib didampingi instruktur)."
elif paket_2019 == 3 and umur_2019 < 17 and sim_2019 == 'y':
    status_akses_2019 = "Identitas tidak valid: Belum cukup umur memiliki SIM."
elif paket_2019 == 3:
    status_akses_2019 = "Anda belum cukup umur dan tidak boleh bawa motor ATV."
elif paket_2019 != 3 and umur_2019 >= 10:
    status_akses_2019 = f"Pengunjung diizinkan menikmati {nama_wahana_2019}."
else:
    status_akses_2019 = f"Pengunjung di bawah umur (wajib didampingi pendamping dewasa untuk {nama_wahana_2019})."

print(f"Status Akses: {status_akses_2019}")

# 4. AKUMULASI DISKON BERTINGKAT MENGGUNAKAN MULTI-IF TERPISAH
subtotal_2019 = harga_satuan_2019 * jumlah_tiket_2019
total_diskon_persen_2019 = 0

if subtotal_2019 >= 200000:
    total_diskon_persen_2019 += 10

if is_member_2019 in ['y', 'ya']:
    total_diskon_persen_2019 += 5

if kode_promo_valid_2019 in ['y', 'ya']:
    total_diskon_persen_2019 += 15

if jumlah_tiket_2019 >= 5:
    total_diskon_persen_2019 += 5

# Kalkulasi Nominal Diskon & Total Bayar
nominal_diskon_2019 = subtotal_2019 * (total_diskon_persen_2019 / 100)
total_bayar_2019 = subtotal_2019 - nominal_diskon_2019

# 5. EVALUASI KELULUSAN AUDIT MENGGUNAKAN IF - ELSE
if total_bayar_2019 > 300000:
    catatan_layanan_2019 = "Selamat! Anda berhak mendapatkan Souvenir Gratis."
else:
    catatan_layanan_2019 = "Terima kasih telah berkunjung."

# OUTPUT RINCIAN PEMBAYARAN
print("\n--- Rincian Pembayaran ---")
print(f"Subtotal Belanja : Rp {subtotal_2019:,.0f}")
print(f"Total Diskon     : {total_diskon_persen_2019}% (Rp {nominal_diskon_2019:,.0f})")
print(f"Total Bayar      : Rp {total_bayar_2019:,.0f}")
print(f"Catatan Layanan  : {catatan_layanan_2019}")
print("Program Selesai")