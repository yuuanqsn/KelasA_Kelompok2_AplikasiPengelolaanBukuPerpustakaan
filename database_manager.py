import mysql.connector
from mysql.connector import Error

from buku import Buku


class DatabaseManager:
    def __init__(self, host: str, user: str, password: str, database: str, port: int = 3306):
        self.__host = host
        self.__user = user
        self.__password = password
        self.__database = database
        self.__port = port
        self.__connection = None

    # ---------- koneksi ----------
    def koneksi(self) -> bool:
        """Membuka koneksi ke database MySQL lalu menyiapkan tabel bila belum ada.

        Database harus sudah dibuat terlebih dahulu (misalnya lewat panel
        filess.io). Koneksi langsung diarahkan ke database tersebut tanpa
        mencoba membuat database baru karena user filess.io tidak memiliki
        izin tersebut. TLS/SSL diaktifkan karena filess.io mewajibkannya.
        """
        try:
            self.__connection = mysql.connector.connect(
                host=self.__host,
                user=self.__user,
                password=self.__password,
                database=self.__database,
                port=self.__port,
                ssl_disabled=False,
                charset="utf8mb4",
                connection_timeout=10,
            )
            cursor = self.__connection.cursor()
            try:
                cursor.execute(
                    """
                    CREATE TABLE IF NOT EXISTS buku (
                        kode_buku     VARCHAR(20)  PRIMARY KEY,
                        judul         VARCHAR(150) NOT NULL,
                        penulis       VARCHAR(100),
                        penerbit      VARCHAR(100),
                        tahun_terbit  INT
                    )
                    """
                )
                cursor.execute(
                    """
                    CREATE TABLE IF NOT EXISTS data_log (
                        id_log             INT AUTO_INCREMENT PRIMARY KEY,
                        jenis_transaksi    ENUM('add', 'find', 'update', 'delete') NOT NULL,
                        tanggal_transaksi  DATE NOT NULL,
                        jam_transaksi      TIME NOT NULL
                    )
                    """
                )
                self.__connection.commit()
            finally:
                cursor.close()
            return True
        except Error as e:
            print(f"[X] Gagal terhubung ke database ({self.__host}): {e}")
            if self.__connection is not None:
                try:
                    self.__connection.close()
                except Error:
                    pass
            self.__connection = None
            return False

    def tutup_koneksi(self):
        if self.__connection is not None and self.__connection.is_connected():
            self.__connection.close()
        self.__connection = None

    def __eksekusi(self, query: str, params: tuple = ()) -> int:
        """Menjalankan query INSERT/UPDATE/DELETE, mengembalikan jumlah baris terpengaruh."""
        cursor = self.__connection.cursor()
        try:
            cursor.execute(query, params)
            self.__connection.commit()
            return cursor.rowcount
        except Error:
            self.__connection.rollback()
            raise
        finally:
            cursor.close()

    # ---------- operasi data buku ----------
    def tambah_buku(self, buku: Buku) -> bool:
        query = (
            "INSERT INTO buku (kode_buku, judul, penulis, penerbit, tahun_terbit) "
            "VALUES (%s, %s, %s, %s, %s)"
        )
        try:
            return self.__eksekusi(query, buku.ke_tuple()) == 1
        except Error as e:
            print(f"[X] Error database: {e}")
            return False

    def cari_buku(self, kode_buku: str) -> Buku:
        query = (
            "SELECT kode_buku, judul, penulis, penerbit, tahun_terbit "
            "FROM buku WHERE kode_buku = %s"
        )
        cursor = self.__connection.cursor()
        try:
            cursor.execute(query, (kode_buku,))
            baris = cursor.fetchone()
        except Error as e:
            print(f"[X] Error database: {e}")
            baris = None
        finally:
            cursor.close()
        if baris is None:
            return None
        return Buku(baris[0], baris[1], baris[2], baris[3], baris[4])

    def hapus_buku(self, kode_buku: str) -> bool:
        try:
            return self.__eksekusi("DELETE FROM buku WHERE kode_buku = %s", (kode_buku,)) > 0
        except Error as e:
            print(f"[X] Error database: {e}")
            return False

    def update_buku(self, kode_buku: str, data: dict) -> bool:
        query = (
            "UPDATE buku SET judul = %s, penulis = %s, penerbit = %s, tahun_terbit = %s "
            "WHERE kode_buku = %s"
        )
        params = (
            data["judul"],
            data["penulis"],
            data["penerbit"],
            data["tahun_terbit"],
            kode_buku,
        )
        try:
            # rowcount bisa 0 bila data sama persis, jadi cukup pastikan tidak error
            self.__eksekusi(query, params)
            return True
        except Error as e:
            print(f"[X] Error database: {e}")
            return False

    def cek_kode_buku(self, kode_buku: str) -> bool:
        """True jika kode buku sudah terdaftar di database."""
        cursor = self.__connection.cursor()
        try:
            cursor.execute("SELECT 1 FROM buku WHERE kode_buku = %s", (kode_buku,))
            return cursor.fetchone() is not None
        finally:
            cursor.close()

    # ---------- operasi data log ----------
    def simpan_log(self, log) -> bool:
        query = (
            "INSERT INTO data_log (jenis_transaksi, tanggal_transaksi, jam_transaksi) "
            "VALUES (%s, %s, %s)"
        )
        params = (log.get_jenis_transaksi(), log.get_tanggal_transaksi(), log.get_jam_transaksi())
        cursor = self.__connection.cursor()
        try:
            cursor.execute(query, params)
            self.__connection.commit()
            log.set_id_log(cursor.lastrowid)
            return True
        except Error as e:
            self.__connection.rollback()
            print(f"[!] Log gagal disimpan: {e}")
            return False
        finally:
            cursor.close()