from data_core import (
    daftar_kategori,
    daftar_layanan,
    daftar_kategori_order,
    daftar_kategori_perhitungan,
    daftar_kategori_persentase,
    daftar_persentase_order,
    daftar_metode_pembayaran,
    daftar_transaksi,
    daftar_transaksi_detail,
    hitung_harga_jual,
)


def tampilkan_kategori(data: dict = daftar_kategori) -> None:
    print("\nDAFTAR KATEGORI:")
    print(f"{'ID':<3} | {'Nama Kategori':<18} | {'Layanan?':^10}")
    print("-" * 38)
    for id_kat, info in data.items():
        status = "Ya" if info["is_layanan"] else "Tidak"
        print(f"{id_kat:<3} | {info['nama_kategori']:<18} | {status:^10}")


def tampilkan_layanan(data: dict = daftar_layanan, id_kategori_order: int | None = None) -> None:
    label_order = (
        f" (Harga Jual: {daftar_kategori_order[id_kategori_order]['keterangan']})"
        if id_kategori_order
        else ""
    )
    print(f"\nDAFTAR LAYANAN JHR LAUNDRY{label_order}:")
    header_harga = "Harga Jual" if id_kategori_order else "Harga Dasar"
    print(f"{'ID':<3} | {'Kategori':<14} | {'Nama Layanan':<22} | {header_harga:>12} | {'Satuan':<7} | {'Status':<10}")
    print("-" * 80)
    for id_lay, info in data.items():
        nama_kat = daftar_kategori[info["id_kategori"]]["nama_kategori"]
        harga = (
            hitung_harga_jual(id_lay, id_kategori_order)
            if id_kategori_order
            else info["harga_dasar"]
        )
        status = "Aktif" if info["active"] else "Nonaktif"
        print(
            f"{id_lay:<3} | {nama_kat:<14} | {info['nama_layanan']:<22} | "
            f"Rp{harga:>9,} | {info['satuan']:<7} | {status:<10}"
        )


def tampilkan_kategori_order(data: dict = daftar_kategori_order) -> None:
    print("\nDAFTAR KATEGORI ORDER:")
    print(f"{'ID':<3} | {'Keterangan Order':<20}")
    print("-" * 28)
    for id_ord, info in data.items():
        print(f"{id_ord:<3} | {info['keterangan']:<20}")


def tampilkan_kategori_perhitungan(data: dict = daftar_kategori_perhitungan) -> None:
    print("\nDAFTAR KATEGORI PERHITUNGAN:")
    print(f"{'ID':<3} | {'Keterangan':<22}")
    print("-" * 30)
    for id_kp, info in data.items():
        print(f"{id_kp:<3} | {info['keterangan']:<22}")


def tampilkan_kategori_persentase(data: dict = daftar_kategori_persentase) -> None:
    print("\nDAFTAR KATEGORI PERSENTASE:")
    print(f"{'ID':<3} | {'Jenis Perhitungan':<20} | {'Kategori Persentase':<22} | {'Persen':>7}")
    print("-" * 60)
    for id_kper, info in data.items():
        jenis = daftar_kategori_perhitungan[info["id_kategori_perhitungan"]]["keterangan"]
        print(f"{id_kper:<3} | {jenis:<20} | {info['kategori']:<22} | {info['persen']:>6.1f}%")


def tampilkan_persentase_order(data: dict = daftar_persentase_order) -> None:
    print("\nDAFTAR PERSENTASE ORDER:")
    print(f"{'ID':<3} | {'Kategori Order':<18} | {'Komponen Persentase':<22} | {'Persen':>7}")
    print("-" * 58)
    for id_po, info in data.items():
        nama_order = daftar_kategori_order[info["id_kategori_order"]]["keterangan"]
        komponen = daftar_kategori_persentase[info["id_kategori_persentase"]]
        print(f"{id_po:<3} | {nama_order:<18} | {komponen['kategori']:<22} | {komponen['persen']:>6.1f}%")


def tampilkan_metode_pembayaran(data: dict = daftar_metode_pembayaran) -> None:
    print("\nDAFTAR METODE PEMBAYARAN:")
    print(f"{'ID':<3} | {'Metode Pembayaran':<18} | {'Beban Merchant':>14}")
    print("-" * 42)
    for id_mp, info in data.items():
        print(f"{id_mp:<3} | {info['keterangan']:<18} | {info['beban_persen']:>13.1f}%")


def tampilkan_transaksi(data: dict = daftar_transaksi) -> None:
    print("\nDAFTAR RIWAYAT TRANSAKSI:")
    print(
        f"{'ID':<3} | {'No Transaksi':<19} | {'Tanggal':<10} | {'Pelanggan':<12} | "
        f"{'Order':<15} | {'Total Bayar':>12} | {'Metode':<12}"
    )
    print("-" * 96)
    if not data:
        print("Belum ada data transaksi.")
        return

    for id_tr, info in data.items():
        order = daftar_kategori_order[info["id_kategori_order"]]["keterangan"]
        metode = daftar_metode_pembayaran[info["id_metode_pembayaran"]]["keterangan"]
        print(
            f"{id_tr:<3} | {info['no_transaksi']:<19} | {info['tanggal']:<10} | {info['nama_pelanggan']:<12} | "
            f"{order:<15} | Rp{info['total_bayar']:>9,} | {metode:<12}"
        )


def tampilkan_transaksi_detail(data: dict = daftar_transaksi_detail) -> None:
    print("\nDAFTAR DETAIL TRANSAKSI:")
    print(f"{'ID':<3} | {'No Transaksi':<19} | {'Layanan':<22} | {'Harga Jual':>11} | {'Qty':>5} | {'Sub Total':>11}")
    print("-" * 82)
    if not data:
        print("Belum ada data detail transaksi.")
        return

    for id_det, info in data.items():
        no_tr = daftar_transaksi[info["id_transaksi"]]["no_transaksi"]
        layanan = daftar_layanan[info["id_layanan"]]["nama_layanan"]
        print(
            f"{id_det:<3} | {no_tr:<19} | {layanan:<22} | "
            f"Rp{info['harga_jual']:>8,} | {info['qty']:>5} | Rp{info['sub_total']:>8,}"
        )


def tampilkan_semua_tabel() -> None:
    tampilkan_kategori()
    tampilkan_layanan()
    tampilkan_kategori_order()
    tampilkan_kategori_perhitungan()
    tampilkan_kategori_persentase()
    tampilkan_persentase_order()
    tampilkan_metode_pembayaran()
    tampilkan_transaksi()
    tampilkan_transaksi_detail()


def cetak_struk_transaksi(id_transaksi: int) -> None:
    tr = daftar_transaksi[id_transaksi]
    jenis_order = daftar_kategori_order[tr["id_kategori_order"]]["keterangan"]
    metode = daftar_metode_pembayaran[tr["id_metode_pembayaran"]]["keterangan"]

    print("\n" + "=" * 48)
    print(f"{'JHR LAUNDRY - STRUK PEMBAYARAN':^48}")
    print("=" * 48)
    print(f"No. Transaksi : {tr['no_transaksi']}")
    print(f"Tanggal/Waktu : {tr['tanggal']} {tr['waktu']}")
    print(f"Pelanggan     : {tr['nama_pelanggan']}")
    print(f"Jenis Order   : {jenis_order}")
    print("-" * 48)

    for det in daftar_transaksi_detail.values():
        if det["id_transaksi"] == id_transaksi:
            lay = daftar_layanan[det["id_layanan"]]
            print(f"{lay['nama_layanan']}")
            print(f"  {det['qty']} {lay['satuan']} x Rp{det['harga_jual']:,} = Rp{det['sub_total']:,}")

    print("-" * 48)
    print(f"{'Subtotal Transaksi':<26}: Rp{tr['total_transaksi']:>12,}")
    print(f"{'Biaya Layanan':<26}: Rp{tr['total_biaya_layanan']:>12,}")
    print(f"{'Pajak Layanan':<26}: Rp{tr['total_pajak_layanan']:>12,}")
    print(f"{'TOTAL BAYAR':<26}: Rp{tr['total_bayar']:>12,}")
    print("-" * 48)
    print(f"Metode Bayar  : {metode}")
    print(f"{'Uang Dibayar':<26}: Rp{tr['uang']:>12,}")
    print(f"{'Kembalian':<26}: Rp{tr['kembali']:>12,}")
    print("=" * 48)
    print(f"{'Terima kasih telah menggunakan JHR Laundry!':^48}")
    print("=" * 48)