import utils
from transaksi_detail import core
from layanan import core as layanan_core

tipe_rincian = dict[str, int | float]
tipe_tabel = dict[int, tipe_rincian]


def tampilkan_daftar(data: tipe_tabel) -> None:
    print("DAFTAR DETAIL TRANSAKSI:")
    print(f"{'ID':<3} | {'ID Transaksi':<12} | {'Layanan':<22} | {'Harga Jual':>11} | {'Qty':>6} | {'Sub Total':>11}")
    print("-" * 80)

    if not data:
        print("Data detail transaksi masih kosong.")
        return

    semua_layanan = layanan_core.ambil_semua_data()
    for id_det, info in data.items():
        id_lay = int(info["id_layanan"])
        nama_lay = str(semua_layanan.get(id_lay, {}).get("nama_layanan", f"ID {id_lay}"))
        print(
            f"{id_det:<3} | {int(info['id_transaksi']):<12} | {nama_lay:<22} | "
            f"Rp{int(info['harga_jual']):>8,} | {info['qty']:>6} | Rp{int(info['sub_total']):>8,}"
        )


def tampilkan_menu() -> None:
    while True:
        print("=== MENU KELOLA TRANSAKSI DETAIL ===")
        print("1. Tampilkan Semua Detail Transaksi")
        print("2. Cari Detail berdasarkan ID Transaksi")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-2): ").strip()

        if pilihan == "1":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
        elif pilihan == "2":
            utils.bersihkan_layar()
            id_tr: int = utils.input_angka("Masukkan ID Transaksi: ")
            utils.bersihkan_layar()
            hasil = core.ambil_detail_by_transaksi(id_tr)
            tampilkan_daftar(hasil)
        elif pilihan == "0":
            utils.bersihkan_layar()
            break
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-2.")