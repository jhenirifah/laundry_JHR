import utils
from layanan import core
from kategori import view as kategori_view, core as kategori_core

tipe_rincian = dict[str, int | float | str | bool]
tipe_tabel = dict[int, tipe_rincian]


def tampilkan_daftar(data: tipe_tabel) -> None:
    print("\nDAFTAR LAYANAN:")
    print(f"{'ID':<3} | {'ID Kategori':<18} | {'Nama Layanan':<20} | {'Deskripsi':<32} | {'Harga Dasar':>12} | {'Satuan':<20} | {'Recommended?':^12} | {'Best Seller?':^12} | {'Express?':^12} | {'Aktif?':^12}")
    print("-" * 220)

    if not data:
        print("Data layanan masih kosong.")
        return

    for id_item, info in data.items():
        print(f"{id_item:<3}" + ' | ' + f"{str(kategori_core.ambil_semua_data().get(int(info['id_kategori']), {}).get('nama_kategori', info['id_kategori'])):<18}" + ' | ' + f"{str(info['nama_layanan']):<20}" + ' | ' + f"{str(info['deskripsi'])[:30]:<32}" + ' | ' + f"Rp{info['harga_dasar']:>9,}" + ' | ' + f"{str(info['satuan']):<20}" + ' | ' + f"{'Ya' if info['recommended'] else 'Tidak':^12}" + ' | ' + f"{'Ya' if info['best_seller'] else 'Tidak':^12}" + ' | ' + f"{'Ya' if info['express'] else 'Tidak':^12}" + ' | ' + f"{'Ya' if info['active'] else 'Tidak':^12}")


def tampilkan_detail(id_data: int, info: tipe_rincian) -> None:
    print(f"\nDetail Layanan ID {id_data}:")
    print(f"- ID Kategori           : {info['id_kategori']}")
    print(f"- Nama Layanan          : {info['nama_layanan']}")
    print(f"- Deskripsi             : {info['deskripsi']}")
    print(f"- Harga Dasar           : {info['harga_dasar']}")
    print(f"- Satuan                : {info['satuan']}")
    print(f"- Recommended?          : {'Ya' if info['recommended'] else 'Tidak'}")
    print(f"- Best Seller?          : {'Ya' if info['best_seller'] else 'Tidak'}")
    print(f"- Express?              : {'Ya' if info['express'] else 'Tidak'}")
    print(f"- Aktif?                : {'Ya' if info['active'] else 'Tidak'}")


def tampilkan_menu() -> None:
    while True:
        print("\n=== MENU KELOLA LAYANAN ===")
        print("1. Tampilkan Semua Layanan")
        print("2. Cari Layanan berdasarkan ID")
        print("3. Cari Layanan berdasarkan Nama")
        print("4. Tambah Layanan")
        print("5. Ubah Layanan")
        print("6. Hapus Layanan")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-6): ").strip()

        if pilihan == "1":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())

        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            id_cari: int = utils.input_angka("\nMasukkan ID Layanan: ")
            utils.bersihkan_layar()
            hasil, pesan = core.cari_data_id(id_cari)
            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail(id_cari, hasil)

        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            kata: str = input("\nMasukkan kata kunci Layanan yang dicari: ")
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
            kategori_view.tampilkan_daftar(kategori_core.ambil_semua_data())
            id_kategori: int = utils.input_angka("Masukkan ID Kategori: ")
            nama_layanan: str = input("Masukkan Nama Layanan: ")
            deskripsi: str = input("Masukkan Deskripsi: ")
            harga_dasar: int = utils.input_angka("Masukkan Harga Dasar: ")
            satuan: str = input("Masukkan Satuan: ")
            recommended: bool = utils.input_ya_tidak("Recommended? (y/n): ")
            best_seller: bool = utils.input_ya_tidak("Best Seller? (y/n): ")
            express: bool = utils.input_ya_tidak("Express? (y/n): ")
            active: bool = utils.input_ya_tidak("Aktif? (y/n): ")
            utils.bersihkan_layar()
            sukses, pesan = core.tambah_data(id_kategori, nama_layanan, deskripsi, harga_dasar, satuan, recommended, best_seller, express, active)
            print(f"\n{pesan}")
            if sukses:
                tampilkan_daftar(core.ambil_semua_data())

        elif pilihan == "5":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            id_ubah: int = utils.input_angka("\nMasukkan ID Layanan yang ingin diubah: ")
            hasil_cek, pesan_cek = core.cari_data_id(id_ubah)
            if not hasil_cek:
                utils.bersihkan_layar()
                print(f"\n{pesan_cek}")
                continue
            kategori_view.tampilkan_daftar(kategori_core.ambil_semua_data())
            id_kategori_baru: int = utils.input_angka("Masukkan ID Kategori: ")
            nama_layanan_baru: str = input("Masukkan Nama Layanan: ")
            deskripsi_baru: str = input("Masukkan Deskripsi: ")
            harga_dasar_baru: int = utils.input_angka("Masukkan Harga Dasar: ")
            satuan_baru: str = input("Masukkan Satuan: ")
            recommended_baru: bool = utils.input_ya_tidak("Recommended? (y/n): ")
            best_seller_baru: bool = utils.input_ya_tidak("Best Seller? (y/n): ")
            express_baru: bool = utils.input_ya_tidak("Express? (y/n): ")
            active_baru: bool = utils.input_ya_tidak("Aktif? (y/n): ")
            utils.bersihkan_layar()
            sukses, pesan = core.ubah_data(id_ubah, id_kategori_baru, nama_layanan_baru, deskripsi_baru, harga_dasar_baru, satuan_baru, recommended_baru, best_seller_baru, express_baru, active_baru)
            print(f"\n{pesan}")
            if sukses:
                tampilkan_daftar(core.ambil_semua_data())

        elif pilihan == "6":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            id_hapus: int = utils.input_angka("\nMasukkan ID Layanan yang ingin dihapus: ")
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