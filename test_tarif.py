from datetime import datetime
from tarif_parkir import hitung_tarif

masuk = datetime(2026, 11, 29, 8, 30)
keluar = datetime(2026, 11, 29, 10, 45)

jam_bulat, biaya_fungsi = hitung_tarif("Mobil", masuk, keluar)

# Perhitungan manual: durasi 2 jam 15 menit -> dibulatkan 3 jam
# Jam pertama Rp 5.000 + 2 jam berikutnya x Rp 3.000 = Rp 11.000
biaya_manual = 5000 + (2 * 3000)

print("=== VERIFIKASI PERHITUNGAN MANUAL ===")
print("Jenis Kendaraan : Mobil")
print("Jam Masuk       : 2026-11-29 08:30")
print("Jam Keluar      : 2026-11-29 10:45")
print("Durasi Asli     : 2 jam 15 menit")
print(f"Durasi Dibulatkan: {jam_bulat} jam")
print(f"Hasil Fungsi    : Rp {biaya_fungsi:,}".replace(",", "."))
print(f"Hasil Manual    : Rp {biaya_manual:,}".replace(",", "."))
print(f"Status Cocok    : {biaya_fungsi == biaya_manual}")