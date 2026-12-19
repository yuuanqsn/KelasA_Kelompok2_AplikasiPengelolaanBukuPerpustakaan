from datetime import datetime


class DataLog:
    JENIS_VALID = ("add", "find", "update", "delete")

    def __init__(self):
        self.__id_log = None
        self.__jenis_transaksi = None
        self.__tanggal_transaksi = None
        self.__jam_transaksi = None

    def get_id_log(self) -> int:
        return self.__id_log

    def get_jenis_transaksi(self) -> str:
        return self.__jenis_transaksi

    def get_tanggal_transaksi(self):
        return self.__tanggal_transaksi

    def get_jam_transaksi(self):
        return self.__jam_transaksi

    def set_id_log(self, id_log: int):
        self.__id_log = id_log

    def catat_log(self, jenis_transaksi: str):
        """Mengisi data log dengan jenis transaksi serta tanggal & jam saat ini."""
        if jenis_transaksi not in self.JENIS_VALID:
            raise ValueError(f"Jenis transaksi tidak valid: {jenis_transaksi}")
        sekarang = datetime.now()
        self.__id_log = None
        self.__jenis_transaksi = jenis_transaksi
        self.__tanggal_transaksi = sekarang.date()
        self.__jam_transaksi = sekarang.time().replace(microsecond=0)

    def simpan_log(self, db) -> bool:
        """Menyimpan log yang sudah dicatat ke database melalui DatabaseManager."""
        if self.__jenis_transaksi is None:
            return False
        return db.simpan_log(self)
