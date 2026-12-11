from kategori.view import tampilkan_menu as menu_kategori
from kategori_perhitungan.view import tampilkan_menu as menu_kategori_perhitungan
from kategori_order.view import tampilkan_menu as menu_kategori_order
from role.view import tampilkan_menu as menu_role
from metode_pembayaran.view import tampilkan_menu as menu_metode_pembayaran
from layanan.view import tampilkan_menu as menu_layanan
from kategori_persentase.view import tampilkan_menu as menu_kategori_persentase
from user.view import tampilkan_menu as menu_user
from persentase_order.view import tampilkan_menu as menu_persentase_order
from transaksi.view import tampilkan_menu as menu_transaksi
from transaksi_detail.view import tampilkan_menu as menu_transaksi_detail
from utils import bersihkan_layar, input_angka


def tampilkan_menu_utama() -> None:
    while True:
        print()
        print("===================================")
        print("    APLIKASI KASIR LAUNDRY JHR   ")
        print("===================================")
        print("1.  Kategori")
        print("2.  Kategori Perhitungan")
        print("3.  Kategori Order")
        print("4.  Role")
        print("5.  Metode Pembayaran")
        print("6.  Layanan")
        print("7.  Kategori Persentase")
        print("8.  User")
        print("9.  Persentase Order")
        print("10. Transaksi")
        print("11. Transaksi Detail")
        print("0.  Keluar Program")

        pilihan: int = input_angka("Pilih menu utama (0-11): ")

        if pilihan == 1:
            bersihkan_layar()
            menu_kategori()
        elif pilihan == 2:
            bersihkan_layar()
            menu_kategori_perhitungan()
        elif pilihan == 3:
            bersihkan_layar()
            menu_kategori_order()
        elif pilihan == 4:
            bersihkan_layar()
            menu_role()
        elif pilihan == 5:
            bersihkan_layar()
            menu_metode_pembayaran()
        elif pilihan == 6:
            bersihkan_layar()
            menu_layanan()
        elif pilihan == 7:
            bersihkan_layar()
            menu_kategori_persentase()
        elif pilihan == 8:
            bersihkan_layar()
            menu_user()
        elif pilihan == 9:
            bersihkan_layar()
            menu_persentase_order()
        elif pilihan == 10:
            bersihkan_layar()
            menu_transaksi()
        elif pilihan == 11:
            bersihkan_layar()
            menu_transaksi_detail()
        elif pilihan == 0:
            print("Terima kasih!")
            print("Program Kasir JHR Laundry selesai.")
            break
        else:
            bersihkan_layar()
            print("Pilihan tidak valid. Silakan ulangi lagi.")