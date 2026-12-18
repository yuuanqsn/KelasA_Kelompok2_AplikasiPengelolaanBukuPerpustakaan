from buku import Buku
from database_manager import DatabaseManager

class Perpustakaan:
    def __init__ (self, db):
        self.__db= db

    def cek_kode_buku(self,kode_buku):
        return self.__db.cek_kode_buku(kode_buku)
        
    def tambah_buku(self, buku):
        if self.cek_kode_buku(buku.get_kode_buku()):
            return False
        return self.__db.tambha_buku(buku)

    def cari_buku(self, kode_buku):
        return self.__db.cek_kode_buku(kode_buku)

    def hapus_buku(self, kode_buku):
        return self.__db.hapus_buku(kode_buku)

    def perbarui_buku(self, kode_buku, data_baru):
        buku= self.__db.cari_buku(kode_buku)
        buku.perbarui_atribut(
            data_baru["judul"],
            data_baru["penulis"],
            data_baru["penerbit"],
            data_baru["tahun_terbit"],
        )
        return self.__db.update_buku(kode_buku, data_baru)
