# CLASS BUKU 
class Buku:
    def __init__(self, kode_buku: str, judul: str, penulis: str, penerbit: str, tahun_terbit: int):
        self.__kode_buku = kode_buku
        self.__judul = judul
        self.__penulis = penulis
        self.__penerbit = penerbit
        self.__tahun_terbit = tahun_terbit

    def get_kode_buku(self) -> str:
        return self.__kode_buku

    def get_judul(self) -> str:
        return self.__judul

    def get_penulis(self) -> str:
        return self.__penulis

    def get_penerbit(self) -> str:
        return self.__penerbit

    def get_tahun_terbit(self) -> int:
        return self.__tahun_terbit

    def tampilkan_info(self):
           print("Kode Buku :", self.__kode_buku)
           print("Judul     :", self.__judul)
           print("Penulis   :", self.__penulis)
           print("Penerbit  :", self.__penerbit)
           print("Tahun     :", self.__tahun_terbit)
   
    def perbarui_atribut(self, judul: str, penulis: str, penerbit: str, tahun_terbit: int):
           """Memperbarui seluruh atribut buku kecuali kode buku."""
           self.__judul = judul
           self.__penulis = penulis
           self.__penerbit = penerbit
           self.__tahun_terbit = tahun_terbit
   
    def ke_tuple(self) -> tuple:
           """Mengubah objek Buku menjadi tuple untuk query INSERT ke database."""
           return (self.__kode_buku, self.__judul, self.__penulis, self.__penerbit, self.__tahun_terbit)
   