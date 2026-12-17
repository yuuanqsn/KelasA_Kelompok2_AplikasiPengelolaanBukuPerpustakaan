# ==========================================
# CLASS MENU CONSOLE (antarmuka pengguna)
# ==========================================
from buku import Buku
from perpustakaan import Perpustakaan


class MenuConsole:
    def __init__(self, perpustakaan: Perpustakaan):
        self.__perpustakaan = perpustakaan

    # ---------- method private ----------
    def __input_data_buku(self) -> Buku:
        kode = input("Masukkan Kode Buku : ").strip()
        if kode == "":
            self.__tampilkan_pesan("[X] Kode buku tidak boleh kosong!")
            return None
        if self.__perpustakaan.cek_kode_buku(kode):
            self.__tampilkan_pesan("[X] Gagal: Kode buku sudah terdaftar!")
            return None

        judul = input("Masukkan Judul     : ").strip()
        penulis = input("Masukkan Penulis   : ").strip()
        penerbit = input("Masukkan Penerbit  : ").strip()
        tahun = input("Masukkan Tahun     : ").strip()

        if judul == "":
            self.__tampilkan_pesan("[X] Judul tidak boleh kosong!")
            return None
        if not tahun.isdigit():
            self.__tampilkan_pesan("[X] Tahun harus berupa angka!")
            return None
        return Buku(kode, judul, penulis, penerbit, int(tahun))

    def __konfirmasi(self, pesan: str) -> bool:
        jawaban = input(f"{pesan} (y/n): ").strip().lower()
        return jawaban == "y"

    def __tampilkan_pesan(self, pesan: str):
        print(pesan)