# Nama : Shayla Almalika Syahreza Putri
# NIM  : 22615066
# Soal 4 - Aplikasi Pengelola Antrean

print("=" * 45)
print("          APLIKASI PENGELOLA ANTREAN")
print("=" * 45)

data_awal = input("Masukkan antrean awal (pisahkan koma): ")
antrean = list(map(str.strip, data_awal.split(",")))

print("\nAntrean awal :", antrean)

nama_baru = input("\nMasukkan nama baru       : ")
antrean.append(nama_baru)

nama_prioritas = input("Masukkan nama prioritas  : ")
antrean.insert(0, nama_prioritas)

print("\nAntrean sebelum pelayanan:", antrean)

dilayani = antrean.pop(0)

print("\n" + "=" * 45)
print("              HASIL PELAYANAN")
print("=" * 45)
print("Nama yang dilayani :", dilayani)
print("Antrean tersisa    :", antrean)
print("Jumlah antrean     :", len(antrean))
print("Dua antrean terdepan:", antrean[:2])
print("=" * 45)