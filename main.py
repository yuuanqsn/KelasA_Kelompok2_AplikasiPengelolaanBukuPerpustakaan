import config
from database_manager import DatabaseManager
from perpustakaan import Perpustakaan
from menu_console import MenuConsole
def main():
    print("===== APLIKASI SISTEM PERPUSTAKAAN =====")
    print(f"Menghubungkan ke MySQL di {config.DB_HOST}:{config.DB_PORT} ...")

    db = DatabaseManager(
        config.DB_HOST,
        config.DB_USER,
        config.DB_PASSWORD,
        config.DB_NAME,
        config.DB_PORT,
    )
    if not db.koneksi():
        print("Aplikasi dihentikan. Periksa pengaturan di config.py.")
        return

    print("[V] Koneksi database berhasil.")
    try:
        perpustakaan = Perpustakaan(db)
        app = MenuConsole(perpustakaan)
        app.jalankan()
    except KeyboardInterrupt:
        print("\n\nAplikasi dihentikan oleh pengguna.")
    finally:
        db.tutup_koneksi()


if __name__ == "__main__":
    main()