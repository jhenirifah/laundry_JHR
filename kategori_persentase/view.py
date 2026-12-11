import utils
from kategori_persentase import core
from kategori_perhitungan import view as kategori_perhitungan_view, core as kategori_perhitungan_core

tipe_rincian = dict[str, int | float | str | bool]
tipe_tabel = dict[int, tipe_rincian]


def tampilkan_daftar(data: tipe_tabel) -> None:
    print("\nDAFTAR KATEGORI PERSENTASE:")
    print(f"{'ID':<3} | {'ID Kategori Perhitungan':<18} | {'Nama Persentase':<20} | {'Besaran Persen (%)':>14}")
    print("-" * 88)

    if not data:
        print("Data kategori persentase masih kosong.")
        return

    for id_item, info in data.items():
        print(f"{id_item:<3}" + ' | ' + f"{str(kategori_perhitungan_core.ambil_semua_data().get(int(info['id_kategori_perhitungan']), {}).get('keterangan', info['id_kategori_perhitungan'])):<18}" + ' | ' + f"{str(info['kategori']):<20}" + ' | ' + f"{info['persen']:>13.1f}%")


def tampilkan_detail(id_data: int, info: tipe_rincian) -> None:
    print(f"\nDetail Kategori Persentase ID {id_data}:")
    print(f"- ID Kategori Perhitungan: {info['id_kategori_perhitungan']}")
    print(f"- Nama Persentase       : {info['kategori']}")
    print(f"- Besaran Persen (%)    : {info['persen']}")


def tampilkan_menu() -> None:
    while True:
        print("\n=== MENU KELOLA KATEGORI PERSENTASE ===")
        print("1. Tampilkan Semua Kategori Persentase")
        print("2. Cari Kategori Persentase berdasarkan ID")
        print("3. Cari Kategori Persentase berdasarkan Nama")
        print("4. Tambah Kategori Persentase")
        print("5. Ubah Kategori Persentase")
        print("6. Hapus Kategori Persentase")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-6): ").strip()

        if pilihan == "1":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())

        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            id_cari: int = utils.input_angka("\nMasukkan ID Kategori Persentase: ")
            utils.bersihkan_layar()
            hasil, pesan = core.cari_data_id(id_cari)
            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail(id_cari, hasil)

        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            kata: str = input("\nMasukkan kata kunci Kategori Persentase yang dicari: ")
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
            kategori_perhitungan_view.tampilkan_daftar(kategori_perhitungan_core.ambil_semua_data())
            id_kategori_perhitungan: int = utils.input_angka("Masukkan ID Kategori Perhitungan: ")
            kategori: str = input("Masukkan Nama Persentase: ")
            persen: float = utils.input_desimal("Masukkan Besaran Persen (%): ")
            utils.bersihkan_layar()
            sukses, pesan = core.tambah_data(id_kategori_perhitungan, kategori, persen)
            print(f"\n{pesan}")
            if sukses:
                tampilkan_daftar(core.ambil_semua_data())

        elif pilihan == "5":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            id_ubah: int = utils.input_angka("\nMasukkan ID Kategori Persentase yang ingin diubah: ")
            hasil_cek, pesan_cek = core.cari_data_id(id_ubah)
            if not hasil_cek:
                utils.bersihkan_layar()
                print(f"\n{pesan_cek}")
                continue
            kategori_perhitungan_view.tampilkan_daftar(kategori_perhitungan_core.ambil_semua_data())
            id_kategori_perhitungan_baru: int = utils.input_angka("Masukkan ID Kategori Perhitungan: ")
            kategori_baru: str = input("Masukkan Nama Persentase: ")
            persen_baru: float = utils.input_desimal("Masukkan Besaran Persen (%): ")
            utils.bersihkan_layar()
            sukses, pesan = core.ubah_data(id_ubah, id_kategori_perhitungan_baru, kategori_baru, persen_baru)
            print(f"\n{pesan}")
            if sukses:
                tampilkan_daftar(core.ambil_semua_data())

        elif pilihan == "6":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            id_hapus: int = utils.input_angka("\nMasukkan ID Kategori Persentase yang ingin dihapus: ")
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