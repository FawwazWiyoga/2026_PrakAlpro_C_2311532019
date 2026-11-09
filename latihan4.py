# ======================================================
# PROGRAM SISTEM PENJUALAN TOKO BUKU DIGI-BOOK
# ======================================================
# Tugas Kamu: Lengkapi bagian TODO 1 sampai TODO 5 di bawah ini!

def main():
    print("=== WELCOME TO DIGI-BOOK STORE ===")
    
    # --------------------------------------------------
    # TODO 1: Minta input nama pembeli dan jumlah buku (integer)
    # --------------------------------------------------
    # Petunjuk: Gunakan input() dan konversi jumlah_buku ke tipe data int
    nama_pembeli = input("Masukkan nama pembeli: ")
    jumlah_buku = int(input("Masukan jumlah buku:"))  # FIXME: Ubah titik-titik ini agar membaca input integer
    
    harga_per_buku = 50000
    
    # --------------------------------------------------
    # TODO 2: Hitung total harga sebelum diskon
    # --------------------------------------------------
    # Petunjuk: total_awal = jumlah_buku dikali harga_per_buku
    total_awal = harga_per_buku * jumlah_buku # FIXME: Tulis rumus perkalian di sini
    
    # --------------------------------------------------
    # TODO 3: Tentukan persentase diskon dengan percabangan (if-elif-else)
    # --------------------------------------------------
    # Aturan diskon:
    # - Jika beli lebih dari atau sama dengan 5 buku -> diskon 0.20 (20%)
    # - Jika beli 3 atau 4 buku -> diskon 0.10 (10%)
    # - Selain itu -> diskon 0.0 (0%)
    if jumlah_buku >= 5:
        diskon = 0.20
    elif jumlah_buku == 3 or jumlah_buku == 4:
            diskon = 0.10
    else:
        diskon = 0.0
    # FIXME: Tambahkan kondisi elif dan else di bawah ini!
    
    
    # --------------------------------------------------
    # TODO 4: Hitung total yang harus dibayar setelah diskon
    # --------------------------------------------------
    # Petunjuk: total_bayar = total_awal - (total_awal * diskon)
    total_bayar = total_awal - ( total_awal * diskon )  # FIXME: Tulis rumus perhitungan total bayar
    
    
    # --------------------------------------------------
    # TODO 5: Tampilkan cetak struk transaksi dengan f-string
    # --------------------------------------------------
    print("\n" + "="*30)
    print("        STRUK TRANSAKSI       ")
    print("="*30)
    print(f"Nama Pembeli : {nama_pembeli}")
    print(f"Jumlah Buku  : {jumlah_buku}")
    print(f"Total Awal   : Rp {total_awal:,.0f}")
    print(f"Diskon       : {diskon * 100:.0f}%")
    print(f"Total Bayar  : Rp {total_bayar:,.0f}")
    # FIXME: Cetak Total Bayar menggunakan f-string di bawah ini!
    
    print("="*30)

if __name__ == "__main__":
    main()