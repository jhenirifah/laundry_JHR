import utils
from transaksi import core
from layanan import core as layanan_core
from kategori_order import core as kategori_order_core, view as kategori_order_view
from metode_pembayaran import core as metode_pembayaran_core, view as metode_pembayaran_view
from user import core as user_core, view as user_view
from transaksi_detail import core as transaksi_detail_core, view as transaksi_detail_view

tipe_rincian = dict[str, int | float | str]
tipe_tabel = dict[int, tipe_rincian]


def tampilkan_daftar(data: tipe_tabel) -> None:
    print("DAFTAR RIWAYAT TRANSAKSI:")
    print(
        f"{'ID':<3} | {'No Transaksi':<19} | {'Tanggal':<10} | {'Kasir':<10} | "
        f"{'Order':<15} | {'Total Bayar':>12} | {'Metode':<12} | {'Laba Kotor':>12}"
    )
    print("-" * 108)

    if not data:
        print("Data transaksi masih kosong.")
        return

    semua_user = user_core.ambil_semua_data()
    semua_order = kategori_order_core.ambil_semua_data()
    semua_metode = metode_pembayaran_core.ambil_semua_data()

    for id_tr, info in data.items():
        nama_kasir = str(semua_user.get(int(info["id_user"]), {}).get("nama", info["id_user"]))
        ket_order = str(semua_order.get(int(info["id_kategori_order"]), {}).get("keterangan", info["id_kategori_order"]))
        ket_metode = str(semua_metode.get(int(info["id_metode_pembayaran"]), {}).get("keterangan", info["id_metode_pembayaran"]))
        print(
            f"{id_tr:<3} | {info['no_transaksi']:<19} | {info['tanggal']:<10} | {nama_kasir:<10} | "
            f"{ket_order:<15} | Rp{int(info['total_bayar']):>9,} | {ket_metode:<12} | Rp{float(info['laba_kotor']):>9,.2f}"
        )


def tampilkan_layanan_dengan_harga_jual(id_kategori_order: int) -> None:
    semua_layanan = layanan_core.ambil_semua_data()
    ket_order = str(kategori_order_core.ambil_semua_data()[id_kategori_order]["keterangan"])
    print(f"DAFTAR LAYANAN AKTIF (Tarif {ket_order}):")
    print(f"{'ID':<3} | {'Nama Layanan':<22} | {'Harga Jual':>12} | {'Satuan':<8}")
    print("-" * 55)
    for id_lay, info in semua_layanan.items():
        if info["active"]:
            harga_jual = core.hitung_harga_jual(id_lay, id_kategori_order)
            print(f"{id_lay:<3} | {str(info['nama_layanan']):<22} | Rp{harga_jual:>9,} | {str(info['satuan']):<8}")


def cetak_struk(id_transaksi: int) -> None:
    hasil, pesan = core.cari_data_id(id_transaksi)
    if not hasil:
        print(f"{pesan}")
        return

    tr = hasil
    nama_kasir = str(user_core.ambil_semua_data().get(int(tr["id_user"]), {}).get("nama", "-"))
    jenis_order = str(kategori_order_core.ambil_semua_data().get(int(tr["id_kategori_order"]), {}).get("keterangan", "-"))
    metode = str(metode_pembayaran_core.ambil_semua_data().get(int(tr["id_metode_pembayaran"]), {}).get("keterangan", "-"))

    print("" + "=" * 48)
    print(f"{'JHR LAUNDRY - STRUK PEMBAYARAN':^48}")
    print("=" * 48)
    print(f"No. Transaksi : {tr['no_transaksi']}")
    print(f"Tanggal/Waktu : {tr['tanggal']} {tr['waktu']}")
    print(f"Kasir         : {nama_kasir}")
    print(f"Jenis Order   : {jenis_order}")
    print("-" * 48)

    semua_layanan = layanan_core.ambil_semua_data()
    rincian = transaksi_detail_core.ambil_detail_by_transaksi(id_transaksi)
    for det in rincian.values():
        lay = semua_layanan.get(int(det["id_layanan"]), {})
        nama_lay = str(lay.get("nama_layanan", f"Layanan #{det['id_layanan']}"))
        satuan = str(lay.get("satuan", ""))
        print(f"{nama_lay}")
        print(f"  {det['qty']} {satuan} x Rp{int(det['harga_jual']):,} = Rp{int(det['sub_total']):,}")

    print("-" * 48)
    print(f"{'Subtotal Transaksi':<26}: Rp{int(tr['total_transaksi']):>12,}")
    print(f"{'Biaya Layanan':<26}: Rp{int(tr['total_biaya_layanan']):>12,}")
    print(f"{'Pajak Layanan':<26}: Rp{int(tr['total_pajak_layanan']):>12,}")
    print(f"{'TOTAL BAYAR':<26}: Rp{int(tr['total_bayar']):>12,}")
    print("-" * 48)
    print(f"Metode Bayar  : {metode}")
    print(f"{'Uang Dibayar':<26}: Rp{int(tr['uang']):>12,}")
    print(f"{'Kembalian':<26}: Rp{int(tr['kembali']):>12,}")
    print("=" * 48)
    print(f"{'Terima kasih telah menggunakan JHR Laundry!':^48}")
    print("=" * 48)


def form_transaksi_baru() -> None:
    print("=== BUAT TRANSAKSI KASIR BARU ===")
    user_view.tampilkan_daftar(user_core.ambil_semua_data())
    id_user: int = utils.input_angka("Pilih ID Kasir / User bertugas: ")
    if id_user not in user_core.ambil_semua_data():
        print("ID User tidak ditemukan.")
        return

    kategori_order_view.tampilkan_daftar(kategori_order_core.ambil_semua_data())
    id_order: int = utils.input_angka("Pilih ID Kategori Order: ")
    if id_order not in kategori_order_core.ambil_semua_data():
        print("ID Kategori Order tidak ditemukan.")
        return

    tampilkan_layanan_dengan_harga_jual(id_order)

    semua_layanan = layanan_core.ambil_semua_data()
    keranjang: list[dict] = []

    while True:
        id_lay: int = utils.input_angka("Masukkan ID Layanan (ketik 0 jika selesai): ")
        if id_lay == 0:
            if not keranjang:
                print("Keranjang masih kosong! Pilih minimal 1 layanan.")
                continue
            break

        if id_lay not in semua_layanan or not semua_layanan[id_lay]["active"]:
            print("ID Layanan tidak ditemukan atau sedang nonaktif.")
            continue

        lay = semua_layanan[id_lay]
        qty_raw: float = utils.input_desimal(f"Masukkan jumlah ({lay['satuan']}): ")
        if qty_raw <= 0:
            print("Jumlah harus lebih dari 0.")
            continue

        qty: int | float = int(qty_raw) if qty_raw.is_integer() else qty_raw
        harga_jual = core.hitung_harga_jual(id_lay, id_order)
        sub_total = round(harga_jual * qty)

        keranjang.append({
            "id_layanan": id_lay,
            "harga_jual": harga_jual,
            "qty": qty,
            "sub_total": sub_total,
        })
        print(f"-> Ditambahkan: {lay['nama_layanan']} ({qty} {lay['satuan']}) = Rp{sub_total:,}")

    tagihan = core.hitung_ringkasan_tagihan(keranjang, id_order)
    print("--- RINGKASAN TAGIHAN ---")
    print(f"Total Transaksi : Rp{tagihan['total_transaksi']:,}")
    print(f"Biaya Layanan   : Rp{tagihan['total_biaya_layanan']:,}")
    print(f"Pajak Layanan   : Rp{tagihan['total_pajak_layanan']:,}")
    print(f"TOTAL BAYAR     : Rp{tagihan['total_bayar']:,}")

    metode_pembayaran_view.tampilkan_daftar(metode_pembayaran_core.ambil_semua_data())
    id_metode: int = utils.input_angka("Pilih ID Metode Pembayaran: ")
    if id_metode not in metode_pembayaran_core.ambil_semua_data():
        print("ID Metode Pembayaran tidak valid.")
        return

    total_bayar = tagihan["total_bayar"]
    if id_metode == 1:
        while True:
            uang: int = utils.input_angka(f"Masukkan uang tunai (minimal Rp{total_bayar:,}): Rp")
            if uang >= total_bayar:
                break
            print("Uang tunai kurang dari total bayar!")
    else:
        uang = total_bayar
        print(f"Pembayaran non-tunai otomatis pas sebesar Rp{uang:,}")

    utils.bersihkan_layar()
    sukses, pesan, id_tr_baru = core.tambah_transaksi(
        id_user=id_user,
        id_kategori_order=id_order,
        keranjang=keranjang,
        tagihan=tagihan,
        id_metode_pembayaran=id_metode,
        uang=uang,
    )
    print(f"{pesan}")
    if sukses:
        cetak_struk(id_tr_baru)


def tampilkan_menu() -> None:
    while True:
        print("\n=== MENU KELOLA TRANSAKSI KASIR ===")
        print("1. Buat Transaksi Baru (Kasir)")
        print("2. Tampilkan Semua Riwayat Transaksi")
        print("3. Cetak Struk Transaksi berdasarkan ID")
        print("4. Lihat Rincian Semua Transaksi Detail")
        print("5. Hapus Transaksi")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-5): ").strip()

        if pilihan == "1":
            utils.bersihkan_layar()
            form_transaksi_baru()
        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            id_cetak: int = utils.input_angka("Masukkan ID Transaksi yang ingin dicetak struknya: ")
            utils.bersihkan_layar()
            cetak_struk(id_cetak)
        elif pilihan == "4":
            utils.bersihkan_layar()
            transaksi_detail_view.tampilkan_daftar(transaksi_detail_core.ambil_semua_data())
        elif pilihan == "5":
            utils.bersihkan_layar()
            tampilkan_daftar(core.ambil_semua_data())
            id_hapus: int = utils.input_angka("Masukkan ID Transaksi yang ingin dihapus: ")
            utils.bersihkan_layar()
            sukses, pesan = core.hapus_transaksi(id_hapus)
            print(f"{pesan}")
        elif pilihan == "0":
            utils.bersihkan_layar()
            break
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-5.")