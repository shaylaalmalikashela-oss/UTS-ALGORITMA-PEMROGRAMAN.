# Nama : Shayla Almalika Syahreza Putri
# NIM  : 22615066
# Soal 3 - Rekap Nilai Praktikum

print("=" * 55)
print("             APLIKASI REKAP NILAI PRAKTIKUM")
print("=" * 55)

data = []

print("\nMasukkan Data 3 Mahasiswa")

nama1 = input("\nNama Mahasiswa 1 : ")
tugas1 = float(input("Nilai Tugas       : "))
kuis1 = float(input("Nilai Kuis        : "))
data.append((nama1, tugas1, kuis1))

nama2 = input("\nNama Mahasiswa 2 : ")
tugas2 = float(input("Nilai Tugas       : "))
kuis2 = float(input("Nilai Kuis        : "))
data.append((nama2, tugas2, kuis2))

nama3 = input("\nNama Mahasiswa 3 : ")
tugas3 = float(input("Nilai Tugas       : "))
kuis3 = float(input("Nilai Kuis        : "))
data.append((nama3, tugas3, kuis3))

total = 0

print("\n" + "=" * 55)
print("                   HASIL REKAP NILAI")
print("=" * 55)
print(f"{'Nama':<15}{'Tugas':>10}{'Kuis':>10}{'Nilai Akhir':>15}")
print("-" * 55)

for nama, tugas, kuis in data:
    akhir = (0.60 * tugas) + (0.40 * kuis)
    total += akhir

    print(f"{nama:<15}{tugas:>10.2f}{kuis:>10.2f}{akhir:>15.2f}")

rata = total / len(data)

print("-" * 55)
print(f"{'Rata-rata kelas':<40}{rata:>15.2f}")
print("=" * 55)