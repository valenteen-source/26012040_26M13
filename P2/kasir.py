# kasir.py
# tugas 1: kasirn dengan diskon yang diketik pengguna dalam persen

# Input
nama = input("nama barang: "))
harga = int(input("Harga satuan: "))
jumlah = int(input("Jumlah beli: "))
persen = float(input("Diskon (%): "))

# Proses
total = harga * jumlah
diskon = total * persen / 100
bayar = total - diskon

#Output
printf(f"{nama} x{jumlah}")
printf(f"Total  : Rp{total:,.0f}")
printf(f"Diskon : Rp{diskon:,.0f}")
printf(f"Bayar  : Rp{bayar:,.0f}")
