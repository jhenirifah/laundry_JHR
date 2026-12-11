import utils
from user import core
from role import view as role_view, core as role_core

tipe_rincian = dict[str, int | float | str | bool]
tipe_tabel = dict[int, tipe_rincian]


def tampilkan_daftar(data: tipe_tabel) -> None:
    print("\nDAFTAR USER:")
    print(f"{'ID':<3} | {'ID Role':<18} | {'Username':<20} | {'Nama Lengkap':<20}")
    print("-" * 88)

    if not data:
        print("Data user masih kosong.")
        return

    for id_item, info in data.items():
        print(f"{id_item:<3}" + ' | ' + f"{str(role_core.ambil_semua_data().get(int(info['id_role']), {}).get('nama_role', info['id_role'])):<18}" + ' | ' + f"{str(info['username']):<20}" + ' | ' + f"{str(info['nama']):<20}")


def tampilkan_detail(id_data: int, info: tipe_rincian) -> None:
    print(f"\nDetail User ID {id_data}:")
    print(f"- ID Role               : {info['id_role']}")
    print(f"- Username              : {info['username']}")
    print(f"- Nama Lengkap          : {info['nama']}")


def tampilkan_menu() -> None:
    while True:
        print("\n=== MENU KELOLA USER ===")
        print("1. Tampilkan Semua User")
        print("2. Cari User berdasarkan ID")
        print("3. Cari User berdasarkan Nama")
        print("4. Tambah User")
        print("5. Ubah User")
        print("6. Hapus User")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-6): ").strip()

        if pilihan == "1":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())

        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            id_cari: int = utils.input_angka("\nMasukkan ID User: ")
            utils.bersihkan_layar()
            hasil, pesan = core.cari_data_id(id_cari)
            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail(id_cari, hasil)

        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            kata: str = input("\nMasukkan kata kunci User yang dicari: ")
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
            role_view.tampilkan_daftar(role_core.ambil_semua_data())
            id_role: int = utils.input_angka("Masukkan ID Role: ")
            username: str = input("Masukkan Username: ")
            password: str = input("Masukkan Password: ")
            nama: str = input("Masukkan Nama Lengkap: ")
            utils.bersihkan_layar()
            sukses, pesan = core.tambah_data(id_role, username, password, nama)
            print(f"\n{pesan}")
            if sukses:
                tampilkan_daftar(core.ambil_semua_data())

        elif pilihan == "5":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            id_ubah: int = utils.input_angka("\nMasukkan ID User yang ingin diubah: ")
            hasil_cek, pesan_cek = core.cari_data_id(id_ubah)
            if not hasil_cek:
                utils.bersihkan_layar()
                print(f"\n{pesan_cek}")
                continue
            role_view.tampilkan_daftar(role_core.ambil_semua_data())
            id_role_baru: int = utils.input_angka("Masukkan ID Role: ")
            username_baru: str = input("Masukkan Username: ")
            password_baru: str = input("Masukkan Password: ")
            nama_baru: str = input("Masukkan Nama Lengkap: ")
            utils.bersihkan_layar()
            sukses, pesan = core.ubah_data(id_ubah, id_role_baru, username_baru, password_baru, nama_baru)
            print(f"\n{pesan}")
            if sukses:
                tampilkan_daftar(core.ambil_semua_data())

        elif pilihan == "6":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            id_hapus: int = utils.input_angka("\nMasukkan ID User yang ingin dihapus: ")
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