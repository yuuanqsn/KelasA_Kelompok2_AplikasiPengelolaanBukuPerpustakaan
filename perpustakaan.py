from buku import Buku
from data_log import DataLog
from database_manager import DatabaseManager

class Perpustakaan:
    def __init__ (self, db):
        self.__db= db
        self.__log= DataLog()

    def __catat(self, jenis_transaksi):
        """Mencatat setiap transaksi (add, find, update, delete) ke tabel data_log."""
        self.__log.catat_log(jenis_transaksi)
        self.__log.simpan_log(self.__db)

    def lihat_log(self):
        """Mengambil riwayat transaksi dari tabel data_log (tidak ikut dicatat sebagai log)."""
        return self.__db.ambil_semua_log()
        
    def cek_kode_buku(self,kode_buku):
        return self.__db.cek_kode_buku(kode_buku)
        
    def tambah_buku(self, buku):
        if self.cek_kode_buku(buku.get_kode_buku()):
            return False
        berhasil= self.__db.tambah_buku(buku)
        if berhasil:
            self.__catat("add")
        return berhasil

    def cari_buku(self, kode_buku):
        buku= self.__db.cari_buku(kode_buku)
        self.__catat("find")
        return buku

    def hapus_buku(self, kode_buku):
        berhasil = self.__db.hapus_buku(kode_buku)
        if berhasil:
            self.__catat("delete")
        return berhasil

    def perbarui_buku(self, kode_buku, data_baru):
        buku= self.__db.cari_buku(kode_buku)
        buku.perbarui_atribut(
            data_baru["judul"],
            data_baru["penulis"],
            data_baru["penerbit"],
            data_baru["tahun_terbit"],
        )
        berhasil = self.__db.update_buku(kode_buku, data_baru)
        if berhasil:
            self.__catat("update")
        return berhasil
