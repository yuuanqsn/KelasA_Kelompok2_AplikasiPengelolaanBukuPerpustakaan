from buku import Buku
from perpustakaan import Perpustakaan


class MenuConsole:
    def __init__(self, perpustakaan: Perpustakaan):
        self.__perpustakaan = perpustakaan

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

    def tampilkan_menu(self):
        print("\n==============================================")
        print("     APLIKASI PENGELOLAAN BUKU PERPUSTAKAAN   ")
        print("==============================================")
        print("1. Tambah Data Buku")
        print("2. Cari Data Buku")
        print("3. Hapus Data Buku")
        print("4. Perbarui Data Buku")
        print("5. Lihat Data Log")
        print("0. Keluar")
        print("==============================================")

    def menu_tambah(self):
        print("\n--- Tambah Data Buku ---")
        buku = self.__input_data_buku()
        if buku is None:
            return
        if self.__perpustakaan.tambah_buku(buku):
            self.__tampilkan_pesan("[V] Data buku berhasil ditambahkan.")
        else:
            self.__tampilkan_pesan("[X] Data buku gagal ditambahkan.")

    def menu_cari(self):
        print("\n--- Cari Data Buku ---")
        kode = input("Masukkan Kode Buku: ").strip()
        buku = self.__perpustakaan.cari_buku(kode)
        if buku is not None:
            buku.tampilkan_info()
        else:
            self.__tampilkan_pesan("[X] Data buku tidak ditemukan.")

    def menu_hapus(self):
        print("\n--- Hapus Data Buku ---")
        kode = input("Masukkan Kode Buku: ").strip()
        buku = self.__perpustakaan.cari_buku(kode)
        if buku is None:
            self.__tampilkan_pesan("[X] Data buku tidak ditemukan.")
            return

        buku.tampilkan_info()
        if not self.__konfirmasi("Yakin ingin menghapus buku ini?"):
            self.__tampilkan_pesan("[!] Penghapusan dibatalkan.")
            return

        if self.__perpustakaan.hapus_buku(kode):
            self.__tampilkan_pesan("[V] Data buku berhasil dihapus.")
        else:
            self.__tampilkan_pesan("[X] Data buku gagal dihapus.")

    def menu_perbarui(self):
        print("\n--- Perbarui Data Buku ---")
        kode = input("Masukkan Kode Buku: ").strip()
        buku = self.__perpustakaan.cari_buku(kode)
        if buku is None:
            self.__tampilkan_pesan("[X] Data buku tidak ditemukan.")
            return

        buku.tampilkan_info()
        print("(Kosongkan input jika tidak ingin mengubah)")
        judul = input(f"Judul Baru ({buku.get_judul()}): ").strip() or buku.get_judul()
        penulis = input(f"Penulis Baru ({buku.get_penulis()}): ").strip() or buku.get_penulis()
        penerbit = input(f"Penerbit Baru ({buku.get_penerbit()}): ").strip() or buku.get_penerbit()
        tahun = input(f"Tahun Baru ({buku.get_tahun_terbit()}): ").strip()

        if tahun == "":
            tahun = buku.get_tahun_terbit()
        elif tahun.isdigit():
            tahun = int(tahun)
        else:
            self.__tampilkan_pesan("[X] Tahun harus berupa angka!")
            return

        data_baru = {
            "judul": judul,
            "penulis": penulis,
            "penerbit": penerbit,
            "tahun_terbit": tahun,
        }
        if self.__perpustakaan.perbarui_buku(kode, data_baru):
            self.__tampilkan_pesan("[V] Data buku berhasil diperbarui.")
        else:
            self.__tampilkan_pesan("[X] Data buku gagal diperbarui.")

    def menu_lihat_log(self):
        print("\n--- Data Log Transaksi ---")
        daftar_log = self.__perpustakaan.lihat_log()
        if not daftar_log:
            self.__tampilkan_pesan("[!] Belum ada data log.")
            return

        print(f"{'ID':<6}{'Jenis':<10}{'Tanggal':<14}{'Jam':<10}")
        print("-" * 40)
        for id_log, jenis, tanggal, jam in daftar_log:
            print(f"{id_log:<6}{jenis:<10}{str(tanggal):<14}{str(jam):<10}")
        print("-" * 40)
        print(f"Total: {len(daftar_log)} transaksi")

    def jalankan(self):
        while True:
            self.tampilkan_menu()
            pilihan = input("Pilih menu (0-4): ").strip()

            if pilihan == "1":
                self.menu_tambah()
            elif pilihan == "2":
                self.menu_cari()
            elif pilihan == "3":
                self.menu_hapus()
            elif pilihan == "4":
                self.menu_perbarui()
            elif pilihan == "5":
                self.menu_lihat_log()
            elif pilihan == "0":
                print("\nTerima kasih telah menggunakan Aplikasi Perpustakaan.")
                break
            else:
                self.__tampilkan_pesan("\n[X] Pilihan menu tidak valid!")