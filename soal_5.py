# Nama : Shayla Almalika Syahreza Putri
# NIM  : 22615066
# Soal 5 - Aplikasi Pengelola Arsip Peserta Praktikum

print("=" * 45)
print("     APLIKASI ARSIP PESERTA PRAKTIKUM")
print("=" * 45)

peserta = []

for i in range(3):
    nama = input(f"Masukkan nama peserta ke-{i + 1}: ")
    peserta.append(nama)

with open("peserta_praktikum.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(peserta) + "\n")

peserta_baru = input("\nMasukkan nama peserta baru: ")

with open("peserta_praktikum.txt", "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")

with open("peserta_praktikum.txt", "r", encoding="utf-8") as file:
    isi_arsip = file.read()

print("\n" + "=" * 45)
print("          DAFTAR PESERTA PRAKTIKUM")
print("=" * 45)
print(isi_arsip)
print("=" * 45)
print("Data peserta berhasil disimpan.")