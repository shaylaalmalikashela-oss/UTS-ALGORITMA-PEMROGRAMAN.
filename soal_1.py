# Nama : Shayla Almalika Syahreza Putri
# NIM  : 22615066
# Soal 1 - Kartu Peserta Praktikum

print("=" * 40)
print("\tKARTU PESERTA PRAKTIKUM ")
print("=" * 40)

nama = input("Masukkan Nama  : ")
nim = input("Masukkan NIM   : ")
kelas = input("Masukkan Kelas : ")

nama = nama.strip().title()
kelas = kelas.strip().upper()

kode = kelas + "-" + nim[-3:]

print("\n" + "=" * 40)
print("\tKARTU PESERTA PRAKTIKUM")
print("=" * 40)
print(f"{'Nama':<12}: {nama}")
print(f"{'NIM':<12}: {nim}")
print(f"{'Kelas':<12}: {kelas}")
print(f"{'Kode':<12}: {kode}")
print("=" * 40)