from buku import Buku
from database_manager import DatabaseManager

class Perpustakaan:
    def __init__ (self, db):
        self.__db= db

    def cek_kode_buku(self,kode_buku)
        return self.__db.cek_kode_buku(kode_buku)
        
    def tambah_buku(self, buku):
        if self.cek_kode_buku(buku.get_kode_buku()):
            return False
        return self.__db.tambha_buku(buku)

    def cari_buku(self, kode_buku):
        return self.__db.cek_kode_buku(kode_buku)

    def hapus_buku(self, kode_buku)
        return self.__db.hapus_buku(kode_buku)
