daftar_kelas_2019 = input().split()
daftar_pengumpul_2019 = input().split()

set_pengumpul_2019 = set(daftar_pengumpul_2019)
jumlah_submitted_2019 = len(set_pengumpul_2019)

set_kelas_2019 = set(daftar_kelas_2019)
set_belum_2019 = set_kelas_2019 - set_pengumpul_2019
jumlah_not_submitted_2019 = len(set_belum_2019)

print(f"Submitted: {jumlah_submitted_2019} students")
print(f"Not submitted: {jumlah_not_submitted_2019} students")

for nomor in daftar_kelas_2019:
    if nomor not in set_pengumpul_2019:
        print(nomor)