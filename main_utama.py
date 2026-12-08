# jhr-laundry/main_utama.py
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
    hitung_ringkasan_tagihan,
    simpan_transaksi,
)
from data_view import (
    tampilkan_kategori,
    tampilkan_layanan,
    tampilkan_kategori_order,
    tampilkan_kategori_perhitungan,
    tampilkan_kategori_persentase,
    tampilkan_persentase_order,
    tampilkan_metode_pembayaran,
    tampilkan_transaksi,
    tampilkan_transaksi_detail,
    tampilkan_semua_tabel,
    cetak_struk_transaksi,
)


def proses_transaksi_baru() -> None:
    print("\n--- BUAT PESANAN LAUNDRY BARU ---")
    nama_pelanggan = input("Masukkan Nama Pelanggan: ").strip()
    if not nama_pelanggan:
        nama_pelanggan = "Pelanggan Umum"

    tampilkan_kategori_order()

    while True:
        try:
            id_order = int(input("\nPilih ID Kategori Order (1-3): "))
            if id_order in daftar_kategori_order:
                break
            print("ID Kategori Order tidak ditemukan.")
        except ValueError:
            print("Masukkan angka yang valid.")

    tampilkan_layanan(id_kategori_order=id_order)

    keranjang: list[dict] = []
    while True:
        try:
            id_lay = int(input("\nMasukkan ID Layanan (ketik 0 untuk selesai memilih): "))
            if id_lay == 0:
                if not keranjang:
                    print("Keranjang masih kosong! Pilih minimal 1 layanan.")
                    continue
                break

            if id_lay not in daftar_layanan:
                print("ID Layanan tidak ditemukan.")
                continue

            lay = daftar_layanan[id_lay]
            if not lay["active"]:
                print(f"Maaf, layanan '{lay['nama_layanan']}' sedang nonaktif.")
                continue

            qty_input = float(input(f"Masukkan jumlah ({lay['satuan']}): "))
            if qty_input <= 0:
                print("Jumlah harus lebih dari 0.")
                continue

            qty: int | float = int(qty_input) if qty_input.is_integer() else qty_input
            harga_jual = hitung_harga_jual(id_lay, id_order)
            sub_total = round(harga_jual * qty)

            keranjang.append({
                "id_layanan": id_lay,
                "nama_layanan": lay["nama_layanan"],
                "harga_jual": harga_jual,
                "qty": qty,
                "sub_total": sub_total,
            })
            print(f"-> Ditambahkan: {lay['nama_layanan']} ({qty} {lay['satuan']}) = Rp{sub_total:,}")
        except ValueError:
            print("Input harus berupa angka.")

    tagihan = hitung_ringkasan_tagihan(keranjang, id_order)

    print("\n--- RINGKASAN TAGIHAN ---")
    print(f"Pelanggan       : {nama_pelanggan}")
    print(f"Total Transaksi : Rp{tagihan['total_transaksi']:,}")
    print(f"Biaya Layanan   : Rp{tagihan['total_biaya_layanan']:,}")
    print(f"Pajak Layanan   : Rp{tagihan['total_pajak_layanan']:,}")
    print(f"TOTAL BAYAR     : Rp{tagihan['total_bayar']:,}")

    tampilkan_metode_pembayaran()
    while True:
        try:
            id_metode = int(input("\nPilih ID Metode Pembayaran: "))
            if id_metode in daftar_metode_pembayaran:
                break
            print("ID Metode Pembayaran tidak valid.")
        except ValueError:
            print("Masukkan angka yang valid.")

    total_bayar = tagihan["total_bayar"]
    if id_metode == 1:
        while True:
            try:
                uang = int(input(f"Masukkan uang tunai (minimal Rp{total_bayar:,}): Rp"))
                if uang >= total_bayar:
                    break
                print("Uang tunai kurang dari total bayar!")
            except ValueError:
                print("Masukkan nominal angka tanpa titik/koma.")
    else:
        uang = total_bayar
        print(f"Pembayaran non-tunai otomatis pas sebesar Rp{uang:,}")

    id_tr_baru = simpan_transaksi(
        nama_pelanggan=nama_pelanggan,
        id_kategori_order=id_order,
        keranjang=keranjang,
        tagihan=tagihan,
        id_metode_pembayaran=id_metode,
        uang=uang,
    )

    print("\nPesanan berhasil diproses!")
    cetak_struk_transaksi(id_tr_baru)


def menu_lihat_tabel() -> None:
    while True:
        print("\n--- PILIH TABEL DATA ---")
        print("1. Daftar Kategori")
        print("2. Daftar Layanan")
        print("3. Daftar Kategori Order")
        print("4. Daftar Kategori Perhitungan")
        print("5. Daftar Kategori Persentase")
        print("6. Daftar Persentase Order")
        print("7. Daftar Metode Pembayaran")
        print("8. Daftar Riwayat Transaksi")
        print("9. Daftar Detail Transaksi")
        print("10. Tampilkan Semua Tabel Sekaligus")
        print("0. Kembali ke Menu Utama")

        sub = input("Pilih tabel (0-10): ").strip()

        if sub == "1":
            tampilkan_kategori(daftar_kategori)
        elif sub == "2":
            tampilkan_layanan(daftar_layanan)
        elif sub == "3":
            tampilkan_kategori_order(daftar_kategori_order)
        elif sub == "4":
            tampilkan_kategori_perhitungan(daftar_kategori_perhitungan)
        elif sub == "5":
            tampilkan_kategori_persentase(daftar_kategori_persentase)
        elif sub == "6":
            tampilkan_persentase_order(daftar_persentase_order)
        elif sub == "7":
            tampilkan_metode_pembayaran(daftar_metode_pembayaran)
        elif sub == "8":
            tampilkan_transaksi(daftar_transaksi)
        elif sub == "9":
            tampilkan_transaksi_detail(daftar_transaksi_detail)
        elif sub == "10":
            tampilkan_semua_tabel()
        elif sub == "0":
            break
        else:
            print("Pilihan tabel tidak valid.")


def jalankan_program() -> None:
    while True:
        print("\n" + "=" * 48)
        print(f"{'SELAMAT DATANG DI JHR LAUNDRY':^48}")
        print("=" * 48)
        print("1. Buat Pesanan Laundry Baru")
        print("2. Lihat Daftar Layanan & Tarif")
        print("3. Lihat Riwayat & Detail Transaksi")
        print("4. Cetak Ulang Struk Transaksi")
        print("5. Lihat Tabel Master Data")
        print("0. Keluar")

        pilihan = input("Pilih menu (0-5): ").strip()

        if pilihan == "1":
            proses_transaksi_baru()
        elif pilihan == "2":
            tampilkan_layanan()
        elif pilihan == "3":
            tampilkan_transaksi()
            tampilkan_transaksi_detail()
        elif pilihan == "4":
            tampilkan_transaksi()
            if not daftar_transaksi:
                continue
            try:
                id_tr = int(input("\nMasukkan ID Transaksi yang ingin dicetak struknya: "))
                if id_tr in daftar_transaksi:
                    cetak_struk_transaksi(id_tr)
                else:
                    print("ID Transaksi tidak ditemukan.")
            except ValueError:
                print("Masukkan angka ID Transaksi.")
        elif pilihan == "5":
            menu_lihat_tabel()
        elif pilihan == "0":
            print("Terima kasih telah menggunakan JHR Laundry.")
            break
        else:
            print("Pilihan tidak valid, silakan pilih angka 0-5.")