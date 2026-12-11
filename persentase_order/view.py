import utils
from persentase_order import core
from kategori_order import view as kategori_order_view, core as kategori_order_core
from kategori_persentase import view as kategori_persentase_view, core as kategori_persentase_core

tipe_rincian = dict[str, int | float | str | bool]
tipe_tabel = dict[int, tipe_rincian]


def tampilkan_daftar(data: tipe_tabel) -> None:
    print("\nDAFTAR PERSENTASE ORDER:")
    print(f"{'ID':<3} | {'ID Kategori Order':<18} | {'ID Kategori Persentase':<18}")
    print("-" * 66)

    if not data:
        print("Data persentase order masih kosong.")
        return

    for id_item, info in data.items():
        print(f"{id_item:<3}" + ' | ' + f"{str(kategori_order_core.ambil_semua_data().get(int(info['id_kategori_order']), {}).get('keterangan', info['id_kategori_order'])):<18}" + ' | ' + f"{str(kategori_persentase_core.ambil_semua_data().get(int(info['id_kategori_persentase']), {}).get('kategori', info['id_kategori_persentase'])):<18}")


def tampilkan_detail(id_data: int, info: tipe_rincian) -> None:
    print(f"\nDetail Persentase Order ID {id_data}:")
    print(f"- ID Kategori Order     : {info['id_kategori_order']}")
    print(f"- ID Kategori Persentase: {info['id_kategori_persentase']}")


def tampilkan_menu() -> None:
    while True:
        print("\n=== MENU KELOLA PERSENTASE ORDER ===")
        print("1. Tampilkan Semua Persentase Order")
        print("2. Cari Persentase Order berdasarkan ID")
        print("3. Tambah Persentase Order")
        print("4. Ubah Persentase Order")
        print("5. Hapus Persentase Order")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-5): ").strip()

        if pilihan == "1":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())

        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            id_cari: int = utils.input_angka("\nMasukkan ID Persentase Order: ")
            utils.bersihkan_layar()
            hasil, pesan = core.cari_data_id(id_cari)
            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail(id_cari, hasil)



        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            print()
            kategori_order_view.tampilkan_daftar(kategori_order_core.ambil_semua_data())
            id_kategori_order: int = utils.input_angka("Masukkan ID Kategori Order: ")
            kategori_persentase_view.tampilkan_daftar(kategori_persentase_core.ambil_semua_data())
            id_kategori_persentase: int = utils.input_angka("Masukkan ID Kategori Persentase: ")
            utils.bersihkan_layar()
            sukses, pesan = core.tambah_data(id_kategori_order, id_kategori_persentase)
            print(f"\n{pesan}")
            if sukses:
                tampilkan_daftar(core.ambil_semua_data())

        elif pilihan == "4":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            id_ubah: int = utils.input_angka("\nMasukkan ID Persentase Order yang ingin diubah: ")
            hasil_cek, pesan_cek = core.cari_data_id(id_ubah)
            if not hasil_cek:
                utils.bersihkan_layar()
                print(f"\n{pesan_cek}")
                continue
            kategori_order_view.tampilkan_daftar(kategori_order_core.ambil_semua_data())
            id_kategori_order_baru: int = utils.input_angka("Masukkan ID Kategori Order: ")
            kategori_persentase_view.tampilkan_daftar(kategori_persentase_core.ambil_semua_data())
            id_kategori_persentase_baru: int = utils.input_angka("Masukkan ID Kategori Persentase: ")
            utils.bersihkan_layar()
            sukses, pesan = core.ubah_data(id_ubah, id_kategori_order_baru, id_kategori_persentase_baru)
            print(f"\n{pesan}")
            if sukses:
                tampilkan_daftar(core.ambil_semua_data())

        elif pilihan == "5":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            id_hapus: int = utils.input_angka("\nMasukkan ID Persentase Order yang ingin dihapus: ")
            utils.bersihkan_layar()
            sukses, pesan = core.hapus_data(id_hapus)
            print(f"\n{pesan}")
            if sukses:
                tampilkan_daftar(core.ambil_semua_data())

        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan ulangi.")