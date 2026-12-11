import utils
from metode_pembayaran import core


tipe_rincian = dict[str, int | float | str | bool]
tipe_tabel = dict[int, tipe_rincian]


def tampilkan_daftar(data: tipe_tabel) -> None:
    print("\nDAFTAR METODE PEMBAYARAN:")
    print(f"{'ID':<3} | {'Metode Pembayaran':<20} | {'Beban Persen (%)':>14}")
    print("-" * 66)

    if not data:
        print("Data metode pembayaran masih kosong.")
        return

    for id_item, info in data.items():
        print(f"{id_item:<3}" + ' | ' + f"{str(info['keterangan']):<20}" + ' | ' + f"{info['beban_persen']:>13.1f}%")


def tampilkan_detail(id_data: int, info: tipe_rincian) -> None:
    print(f"\nDetail Metode Pembayaran ID {id_data}:")
    print(f"- Metode Pembayaran     : {info['keterangan']}")
    print(f"- Beban Persen (%)      : {info['beban_persen']}")


def tampilkan_menu() -> None:
    while True:
        print("\n=== MENU KELOLA METODE PEMBAYARAN ===")
        print("1. Tampilkan Semua Metode Pembayaran")
        print("2. Cari Metode Pembayaran berdasarkan ID")
        print("3. Cari Metode Pembayaran berdasarkan Nama")
        print("4. Tambah Metode Pembayaran")
        print("5. Ubah Metode Pembayaran")
        print("6. Hapus Metode Pembayaran")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-6): ").strip()

        if pilihan == "1":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())

        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            id_cari: int = utils.input_angka("\nMasukkan ID Metode Pembayaran: ")
            utils.bersihkan_layar()
            hasil, pesan = core.cari_data_id(id_cari)
            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail(id_cari, hasil)

        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            kata: str = input("\nMasukkan kata kunci Metode Pembayaran yang dicari: ")
            utils.bersihkan_layar()
            hasil, pesan = core.cari_data_nama(kata)
            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_daftar(hasil)

        elif pilihan == "4":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            print()
            keterangan: str = input("Masukkan Metode Pembayaran: ")
            beban_persen: float = utils.input_desimal("Masukkan Beban Persen (%): ")
            utils.bersihkan_layar()
            sukses, pesan = core.tambah_data(keterangan, beban_persen)
            print(f"\n{pesan}")
            if sukses:
                tampilkan_daftar(core.ambil_semua_data())

        elif pilihan == "5":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            id_ubah: int = utils.input_angka("\nMasukkan ID Metode Pembayaran yang ingin diubah: ")
            hasil_cek, pesan_cek = core.cari_data_id(id_ubah)
            if not hasil_cek:
                utils.bersihkan_layar()
                print(f"\n{pesan_cek}")
                continue
            keterangan_baru: str = input("Masukkan Metode Pembayaran: ")
            beban_persen_baru: float = utils.input_desimal("Masukkan Beban Persen (%): ")
            utils.bersihkan_layar()
            sukses, pesan = core.ubah_data(id_ubah, keterangan_baru, beban_persen_baru)
            print(f"\n{pesan}")
            if sukses:
                tampilkan_daftar(core.ambil_semua_data())

        elif pilihan == "6":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            id_hapus: int = utils.input_angka("\nMasukkan ID Metode Pembayaran yang ingin dihapus: ")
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