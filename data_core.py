from datetime import datetime

daftar_kategori: dict[int, dict[str, str | bool]] = {
    1: {"nama_kategori": "Cuci Kiloan", "is_layanan": True},
    2: {"nama_kategori": "Cuci Satuan", "is_layanan": True},
    3: {"nama_kategori": "Dry Clean", "is_layanan": True},
    4: {"nama_kategori": "Tambahan", "is_layanan": False},
}

daftar_layanan: dict[int, dict[str, int | str | bool]] = {
    1: {
        "id_kategori": 1,
        "nama_layanan": "Cuci Kering Kiloan",
        "deskripsi": "Cuci dan kering pakaian harian, hasil bersih dan wangi (per kg)",
        "harga_dasar": 3000,
        "satuan": "kg",
        "recommended": False,
        "best_seller": True,
        "express": True,
        "active": True,
    },
    2: {
        "id_kategori": 1,
        "nama_layanan": "Cuci Setrika Kiloan",
        "deskripsi": "Cuci, kering, dan setrika rapi siap pakai (per kg)",
        "harga_dasar": 4000,
        "satuan": "kg",
        "recommended": True,
        "best_seller": True,
        "express": True,
        "active": True,
    },
    3: {
        "id_kategori": 1,
        "nama_layanan": "Setrika Saja Kiloan",
        "deskripsi": "Setrika pakaian yang sudah bersih agar rapi dan licin (per kg)",
        "harga_dasar": 2600,
        "satuan": "kg",
        "recommended": False,
        "best_seller": False,
        "express": True,
        "active": True,
    },
    4: {
        "id_kategori": 2,
        "nama_layanan": "Cuci Bedcover",
        "deskripsi": "Cuci bedcover single atau double hingga kering dan lembut (per pcs)",
        "harga_dasar": 20000,
        "satuan": "pcs",
        "recommended": False,
        "best_seller": False,
        "express": False,
        "active": True,
    },
    5: {
        "id_kategori": 2,
        "nama_layanan": "Cuci Selimut",
        "deskripsi": "Cuci selimut tebal atau tipis, bebas bau apek (per pcs)",
        "harga_dasar": 12000,
        "satuan": "pcs",
        "recommended": False,
        "best_seller": False,
        "express": False,
        "active": True,
    },
    6: {
        "id_kategori": 2,
        "nama_layanan": "Cuci Sepatu",
        "deskripsi": "Cuci sepatu sneakers bagian luar dan dalam (per pasang)",
        "harga_dasar": 16000,
        "satuan": "pasang",
        "recommended": True,
        "best_seller": False,
        "express": False,
        "active": True,
    },
    7: {
        "id_kategori": 3,
        "nama_layanan": "Dry Clean Jas",
        "deskripsi": "Dry clean jas dengan pelurusan dan finishing rapi (per pcs)",
        "harga_dasar": 24000,
        "satuan": "pcs",
        "recommended": False,
        "best_seller": True,
        "express": True,
        "active": True,
    },
    8: {
        "id_kategori": 3,
        "nama_layanan": "Dry Clean Gaun",
        "deskripsi": "Dry clean gaun pesta dengan perawatan bahan halus (per pcs)",
        "harga_dasar": 30000,
        "satuan": "pcs",
        "recommended": True,
        "best_seller": False,
        "express": False,
        "active": True,
    },
    9: {
        "id_kategori": 4,
        "nama_layanan": "Parfum Premium",
        "deskripsi": "Tambahan parfum premium untuk seluruh cucian dalam satu order",
        "harga_dasar": 2000,
        "satuan": "order",
        "recommended": False,
        "best_seller": False,
        "express": False,
        "active": True,
    },
    10: {
        "id_kategori": 4,
        "nama_layanan": "Pelembut Ekstra",
        "deskripsi": "Tambahan pelembut pakaian ekstra untuk satu order",
        "harga_dasar": 1000,
        "satuan": "order",
        "recommended": False,
        "best_seller": False,
        "express": False,
        "active": False,
    },
}

daftar_kategori_order: dict[int, dict[str, str]] = {
    1: {"keterangan": "Antar Jemput"},
    2: {"keterangan": "Datang Langsung"},
    3: {"keterangan": "Online Order"},
}

daftar_kategori_perhitungan: dict[int, dict[str, str]] = {
    1: {"keterangan": "Harga Dasar"},
    2: {"keterangan": "Markup Channel"},
    3: {"keterangan": "Struk Subtotal"},
    4: {"keterangan": "Struk Pajak"},
}

daftar_kategori_persentase: dict[int, dict[str, int | str | float]] = {
    1: {"id_kategori_perhitungan": 1, "kategori": "Target Profit", "persen": 22.5},
    2: {"id_kategori_perhitungan": 1, "kategori": "Biaya Tenaga Kerja", "persen": 12.5},
    3: {"id_kategori_perhitungan": 1, "kategori": "Biaya Operasional", "persen": 15.0},
    4: {"id_kategori_perhitungan": 2, "kategori": "Komisi Order Online", "persen": 10.0},
    5: {"id_kategori_perhitungan": 3, "kategori": "Biaya Layanan", "persen": 5.0},
    6: {"id_kategori_perhitungan": 4, "kategori": "Pajak Layanan", "persen": 10.0},
}

daftar_persentase_order: dict[int, dict[str, int]] = {
    1: {"id_kategori_order": 1, "id_kategori_persentase": 1},
    2: {"id_kategori_order": 1, "id_kategori_persentase": 2},
    3: {"id_kategori_order": 1, "id_kategori_persentase": 3},
    4: {"id_kategori_order": 1, "id_kategori_persentase": 5},
    5: {"id_kategori_order": 1, "id_kategori_persentase": 6},
    6: {"id_kategori_order": 2, "id_kategori_persentase": 1},
    7: {"id_kategori_order": 2, "id_kategori_persentase": 2},
    8: {"id_kategori_order": 2, "id_kategori_persentase": 3},
    9: {"id_kategori_order": 2, "id_kategori_persentase": 6},
    10: {"id_kategori_order": 3, "id_kategori_persentase": 1},
    11: {"id_kategori_order": 3, "id_kategori_persentase": 2},
    12: {"id_kategori_order": 3, "id_kategori_persentase": 3},
    13: {"id_kategori_order": 3, "id_kategori_persentase": 4},
    14: {"id_kategori_order": 3, "id_kategori_persentase": 6},
}

daftar_metode_pembayaran: dict[int, dict[str, str | float]] = {
    1: {"keterangan": "Tunai", "beban_persen": 0.0},
    2: {"keterangan": "Qris", "beban_persen": 0.7},
    3: {"keterangan": "Kartu Debit", "beban_persen": 1.0},
    4: {"keterangan": "Kartu Kredit", "beban_persen": 2.0},
    5: {"keterangan": "Transfer", "beban_persen": 0.0},
    6: {"keterangan": "E-Wallet", "beban_persen": 0.7},
}

# Dimulai kosong dari 0
daftar_transaksi: dict[int, dict[str, int | float | str]] = {}
daftar_transaksi_detail: dict[int, dict[str, int | float]] = {}


# --- FUNGSI PERHITUNGAN & PENYIMPANAN ---

def ambil_persen_order(id_kategori_order: int) -> dict[str, float]:
    """Mengambil komponen persentase yang berlaku pada kategori order tertentu."""
    hasil: dict[str, float] = {}
    for row in daftar_persentase_order.values():
        if row["id_kategori_order"] == id_kategori_order:
            kp = daftar_kategori_persentase[row["id_kategori_persentase"]]
            hasil[str(kp["kategori"])] = float(kp["persen"])
    return hasil


def hitung_harga_jual(id_layanan: int, id_kategori_order: int) -> int:
    """Menghitung harga jual satuan berdasarkan harga dasar + markup channel order."""
    harga_dasar = int(daftar_layanan[id_layanan]["harga_dasar"])
    persen_aktif = ambil_persen_order(id_kategori_order)
    total_markup = (
        persen_aktif.get("Target Profit", 0.0)
        + persen_aktif.get("Biaya Tenaga Kerja", 0.0)
        + persen_aktif.get("Biaya Operasional", 0.0)
        + persen_aktif.get("Komisi Order Online", 0.0)
    )
    return round(harga_dasar * (1 + total_markup / 100))


def hitung_ringkasan_tagihan(keranjang: list[dict], id_kategori_order: int) -> dict[str, int]:
    """Menghitung subtotal, biaya layanan, pajak layanan, dan total bayar."""
    total_transaksi = sum(int(item["sub_total"]) for item in keranjang)
    persen_aktif = ambil_persen_order(id_kategori_order)

    total_biaya_layanan = round(total_transaksi * persen_aktif.get("Biaya Layanan", 0.0) / 100)
    total_pajak_layanan = round(
        (total_transaksi + total_biaya_layanan) * persen_aktif.get("Pajak Layanan", 0.0) / 100
    )
    total_bayar = total_transaksi + total_biaya_layanan + total_pajak_layanan

    return {
        "total_transaksi": total_transaksi,
        "total_biaya_layanan": total_biaya_layanan,
        "total_pajak_layanan": total_pajak_layanan,
        "total_bayar": total_bayar,
    }


def simpan_transaksi(
    nama_pelanggan: str,
    id_kategori_order: int,
    keranjang: list[dict],
    tagihan: dict[str, int],
    id_metode_pembayaran: int,
    uang: int,
) -> int:
    """Menyimpan transaksi induk dan rinciannya mulai dari ID 1, lalu mengembalikan id_transaksi baru."""
    total_bayar = tagihan["total_bayar"]
    kembali = uang - total_bayar
    beban_persen = float(daftar_metode_pembayaran[id_metode_pembayaran]["beban_persen"])
    laba_kotor = round(total_bayar - (beban_persen * total_bayar / 100), 2)

    id_tr_baru = max(daftar_transaksi.keys(), default=0) + 1
    kode_order = "".join([kata[0] for kata in daftar_kategori_order[id_kategori_order]["keterangan"].split()])
    sekarang = datetime.now()
    no_transaksi = f"TR-{kode_order}-{sekarang.strftime('%Y%m%d')}-{id_tr_baru:03d}"

    daftar_transaksi[id_tr_baru] = {
        "no_transaksi": no_transaksi,
        "tanggal": sekarang.strftime("%Y-%m-%d"),
        "waktu": sekarang.strftime("%H:%M:%S"),
        "nama_pelanggan": nama_pelanggan,
        "id_kategori_order": id_kategori_order,
        "total_transaksi": tagihan["total_transaksi"],
        "total_biaya_layanan": tagihan["total_biaya_layanan"],
        "total_pajak_layanan": tagihan["total_pajak_layanan"],
        "total_bayar": total_bayar,
        "id_metode_pembayaran": id_metode_pembayaran,
        "uang": uang,
        "kembali": kembali,
        "laba_kotor": laba_kotor,
    }

    id_det_baru = max(daftar_transaksi_detail.keys(), default=0) + 1
    for item in keranjang:
        daftar_transaksi_detail[id_det_baru] = {
            "id_transaksi": id_tr_baru,
            "id_layanan": item["id_layanan"],
            "harga_jual": item["harga_jual"],
            "qty": item["qty"],
            "sub_total": item["sub_total"],
        }
        id_det_baru += 1

    return id_tr_baru