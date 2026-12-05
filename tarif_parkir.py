import math
import tkinter as tk
from datetime import datetime
from tkinter import ttk, messagebox

FORMAT_WAKTU = "%Y-%m-%d %H:%M"

# Tarif: (jam pertama, jam berikutnya, maksimum per 24 jam) dalam Rupiah
TARIF = {
    "Motor": (2000, 1000, 10000),
    "Mobil": (5000, 3000, 30000),
    "Truk/Bus": (8000, 5000, 50000),
}


def hitung_tarif(jenis, masuk, keluar):
    """Mengembalikan (durasi_jam_dibulatkan, total_biaya)."""
    jam_pertama, jam_lanjut, maks_harian = TARIF[jenis]

    selisih = keluar - masuk
    if selisih.total_seconds() < 0:
        raise ValueError("Jam keluar tidak boleh lebih awal dari jam masuk.")

    # Pembulatan ke atas per jam, minimal 1 jam
    total_jam = max(1, math.ceil(selisih.total_seconds() / 3600))

    hari_penuh, sisa_jam = divmod(total_jam, 24)
    biaya = hari_penuh * maks_harian

    if sisa_jam > 0:
        biaya_sisa = jam_pertama + (sisa_jam - 1) * jam_lanjut
        biaya += min(biaya_sisa, maks_harian)

    return total_jam, biaya


def rupiah(angka):
    return "Rp {:,.0f}".format(angka).replace(",", ".")


class AplikasiParkir(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Kalkulator Tarif Parkir")
        self.resizable(True, True)
        self.minsize(420, 480)
        self.configure(padx=20, pady=20)

        # Membuat kolom dan baris utama fleksibel saat ukuran jendela diubah
        self.columnconfigure(0, weight=0)
        self.columnconfigure(1, weight=1)
        self.columnconfigure(2, weight=0)
        self.rowconfigure(7, weight=1)
        self.rowconfigure(8, weight=1)

        self.var_plat = tk.StringVar()
        self.var_jenis = tk.StringVar(value="Motor")
        self.var_masuk = tk.StringVar(value=datetime.now().strftime(FORMAT_WAKTU))
        self.var_keluar = tk.StringVar(value=datetime.now().strftime(FORMAT_WAKTU))

        self.buat_widget()

    def buat_widget(self):
        ttk.Label(
            self, text="ETIKET PARKIR", font=("Arial", 16, "bold"), anchor="center"
        ).grid(row=0, column=0, columnspan=3, sticky="ew", pady=(0, 15))

        # Input
        ttk.Label(self, text="Plat Nomor").grid(row=1, column=0, sticky="w", pady=4)
        ttk.Entry(self, textvariable=self.var_plat).grid(
            row=1, column=1, columnspan=2, sticky="ew"
        )

        ttk.Label(self, text="Jenis Kendaraan").grid(row=2, column=0, sticky="w", pady=4)
        ttk.Combobox(
            self,
            textvariable=self.var_jenis,
            values=list(TARIF.keys()),
            state="readonly",
        ).grid(row=2, column=1, columnspan=2, sticky="ew")

        ttk.Label(self, text="Jam Masuk").grid(row=3, column=0, sticky="w", pady=4)
        ttk.Entry(self, textvariable=self.var_masuk).grid(row=3, column=1, sticky="ew")
        ttk.Button(
            self, text="Sekarang", width=10,
            command=lambda: self.var_masuk.set(datetime.now().strftime(FORMAT_WAKTU)),
        ).grid(row=3, column=2, padx=(5, 0))

        ttk.Label(self, text="Jam Keluar").grid(row=4, column=0, sticky="w", pady=4)
        ttk.Entry(self, textvariable=self.var_keluar).grid(row=4, column=1, sticky="ew")
        ttk.Button(
            self, text="Sekarang", width=10,
            command=lambda: self.var_keluar.set(datetime.now().strftime(FORMAT_WAKTU)),
        ).grid(row=4, column=2, padx=(5, 0))

        ttk.Label(
            self, text="Format: TTTT-BB-HH JJ:MM  (contoh 2026-11-27 08:30)",
            foreground="gray",
        ).grid(row=5, column=0, columnspan=3, sticky="ew", pady=(0, 8))

        # Tombol
        frame_tombol = ttk.Frame(self)
        frame_tombol.grid(row=6, column=0, columnspan=3, pady=8)
        ttk.Button(frame_tombol, text="Hitung", command=self.hitung).pack(side="left", padx=5)
        ttk.Button(frame_tombol, text="Reset", command=self.reset).pack(side="left", padx=5)

        # Hasil
        self.frame_hasil = ttk.LabelFrame(self, text="Hasil", padding=10)
        self.frame_hasil.grid(row=7, column=0, columnspan=3, sticky="nsew", pady=(5, 10))

        self.lbl_hasil = tk.Label(
            self.frame_hasil, text="-", justify="left", anchor="w",
            font=("Consolas", 10),
        )
        self.lbl_hasil.pack(fill="x", anchor="w")

        self.lbl_total = tk.Label(
            self.frame_hasil, text="Total: Rp 0", font=("Arial", 14, "bold"), fg="#0a7d2c", anchor="w"
        )
        self.lbl_total.pack(fill="x", anchor="w", pady=(6, 0))

        # Tabel tarif
        frame_tarif = ttk.LabelFrame(self, text="Daftar Tarif", padding=10)
        frame_tarif.grid(row=8, column=0, columnspan=3, sticky="nsew")

        kolom = ("Jenis", "Jam Pertama", "Jam Berikutnya", "Maks/Hari")
        tabel = ttk.Treeview(frame_tarif, columns=kolom, show="headings", height=3)
        for k in kolom:
            tabel.heading(k, text=k)
            tabel.column(k, width=100, anchor="center", stretch=True)
        for jenis, (a, b, c) in TARIF.items():
            tabel.insert("", "end", values=(jenis, rupiah(a), rupiah(b), rupiah(c)))
        tabel.pack(fill="both", expand=True)

    def hitung(self):
        plat = self.var_plat.get().strip().upper()
        if not plat:
            messagebox.showwarning("Peringatan", "Plat nomor belum diisi.")
            return

        try:
            masuk = datetime.strptime(self.var_masuk.get().strip(), FORMAT_WAKTU)
            keluar = datetime.strptime(self.var_keluar.get().strip(), FORMAT_WAKTU)
        except ValueError:
            messagebox.showerror("Error", "Format waktu salah.\nGunakan: TTTT-BB-HH JJ:MM")
            return

        try:
            jam, total = hitung_tarif(self.var_jenis.get(), masuk, keluar)
        except ValueError as e:
            messagebox.showerror("Error", str(e))
            return

        durasi = keluar - masuk
        menit_total = int(durasi.total_seconds() // 60)
        teks = (
            f"Plat Nomor : {plat}\n"
            f"Kendaraan  : {self.var_jenis.get()}\n"
            f"Durasi     : {menit_total // 60} jam {menit_total % 60} menit\n"
            f"Dibulatkan : {jam} jam"
        )
        self.lbl_hasil.config(text=teks)
        self.lbl_total.config(text=f"Total: {rupiah(total)}")

    def reset(self):
        sekarang = datetime.now().strftime(FORMAT_WAKTU)
        self.var_plat.set("")
        self.var_jenis.set("Motor")
        self.var_masuk.set(sekarang)
        self.var_keluar.set(sekarang)
        self.lbl_hasil.config(text="-")
        self.lbl_total.config(text="Total: Rp 0")


if __name__ == "__main__":
    AplikasiParkir().mainloop()