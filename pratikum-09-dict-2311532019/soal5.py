n = int(input())
kas_2019 = {}  

for _ in range(n):
    baris_2019 = input().split()
    nama_2019 = baris_2019[0]
    nominal_2019 = int(baris_2019[1])
    
    if nama in kas_2019:
        kas_2019[nama] += nominal_2019
    else:
        kas_2019[nama] = nominal_2019


for nama, total in kas_2019.items():
    print(f"{nama}: {total}")


total_kas = sum(kas_2019.values())
print(f"Total cash: {total_kas}")


top_nama = ""
top_total = -1

for nama, total in kas_2019.items():
    if total > top_total:
        top_total = total
        top_nama = nama

print(f"Top contributor: {top_nama} ({top_total})")