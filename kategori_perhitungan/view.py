import utils
from kategori_perhitungan import core


tipe_rincian = dict[str, int | float | str | bool]
tipe_tabel = dict[int, tipe_rincian]


def tampilkan_daftar(data: tipe_tabel) -> None:
    print("\nDAFTAR KATEGORI PERHITUNGAN:")
    print(f"{'ID':<3} | {'Keterangan':<20}")
    print("-" * 44)

    if not data:
        print("Data kategori perhitungan masih kosong.")
        return

    for id_item, info in data.items():
        print(f"{id_item:<3}" + ' | ' + f"{str(info['keterangan']):<20}")


def tampilkan_detail(id_data: int, info: tipe_rincian) -> None:
    print(f"\nDetail Kategori Perhitungan ID {id_data}:")
    print(f"- Keterangan            : {info['keterangan']}")


def tampilkan_menu() -> None:
    while True:
        print("\n=== MENU KELOLA KATEGORI PERHITUNGAN ===")
        print("1. Tampilkan Semua Kategori Perhitungan")
        print("2. Cari Kategori Perhitungan berdasarkan ID")
        print("3. Cari Kategori Perhitungan berdasarkan Nama")
        print("4. Tambah Kategori Perhitungan")
        print("5. Ubah Kategori Perhitungan")
        print("6. Hapus Kategori Perhitungan")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-6): ").strip()

        if pilihan == "1":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())

        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            id_cari: int = utils.input_angka("\nMasukkan ID Kategori Perhitungan: ")
            utils.bersihkan_layar()
            hasil, pesan = core.cari_data_id(id_cari)
            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail(id_cari, hasil)

        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            kata: str = input("\nMasukkan kata kunci Kategori Perhitungan yang dicari: ")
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
            keterangan: str = input("Masukkan Keterangan: ")
            utils.bersihkan_layar()
            sukses, pesan = core.tambah_data(keterangan)
            print(f"\n{pesan}")
            if sukses:
                tampilkan_daftar(core.ambil_semua_data())

        elif pilihan == "5":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            id_ubah: int = utils.input_angka("\nMasukkan ID Kategori Perhitungan yang ingin diubah: ")
            hasil_cek, pesan_cek = core.cari_data_id(id_ubah)
            if not hasil_cek:
                utils.bersihkan_layar()
                print(f"\n{pesan_cek}")
                continue
            keterangan_baru: str = input("Masukkan Keterangan: ")
            utils.bersihkan_layar()
            sukses, pesan = core.ubah_data(id_ubah, keterangan_baru)
            print(f"\n{pesan}")
            if sukses:
                tampilkan_daftar(core.ambil_semua_data())

        elif pilihan == "6":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            id_hapus: int = utils.input_angka("\nMasukkan ID Kategori Perhitungan yang ingin dihapus: ")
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