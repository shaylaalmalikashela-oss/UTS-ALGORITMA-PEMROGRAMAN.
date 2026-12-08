# Nama : Shayla Almalika Syahreza Putri
# NIM  : 22615066
# Soal 2 - Aplikasi Kasir Praktikum

print("=" * 45)
print("\tAPLIKASI KASIR PRAKTIKUM")
print("=" * 45)

nama_barang = input("Masukkan nama barang  : ")
harga_barang = float(input("Masukkan harga barang : Rp"))
jumlah = int(input("Masukkan jumlah beli  : "))

produk = (nama_barang, harga_barang)

nama, harga = produk
subtotal = harga * jumlah

if subtotal >= 150000:
    diskon = subtotal * 0.10
else:
    diskon = 0

bayar = subtotal - diskon

print("\n" + "=" * 45)
print("\tNOTA PEMBELIAN")
print("=" * 45)
print(f"{'Nama Barang':<20}: {nama}")
print(f"{'Jumlah':<20}: {jumlah:>10}")
print(f"{'Harga':<20}: Rp{harga:>12,.2f}")
print(f"{'Subtotal':<20}: Rp{subtotal:>12,.2f}")
print(f"{'Diskon':<20}: Rp{diskon:>12,.2f}")
print(f"{'Total Bayar':<20}: Rp{bayar:>12,.2f}")
print("=" * 45)
print("\tTERIMA KASIH TELAH MEMBELI")
print("=" * 45)