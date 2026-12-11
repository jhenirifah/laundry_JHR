import json
import os
from datetime import datetime
from layanan import core as layanan_core
from kategori_order import core as kategori_order_core
from kategori_persentase import core as kategori_persentase_core
from persentase_order import core as persentase_order_core
from metode_pembayaran import core as metode_pembayaran_core
from user import core as user_core
from transaksi_detail import core as transaksi_detail_core

tipe_rincian = dict[str, int | float | str]
tipe_tabel = dict[int, tipe_rincian]

FILE_JSON: str = "data/transaksi.json"


def simpan_data(data: tipe_tabel) -> None:
    os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
    with open(FILE_JSON, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def muat_data() -> tipe_tabel:
    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}
    with open(FILE_JSON, "r", encoding="utf-8") as file:
        data_mentah: dict[str, tipe_rincian] = json.load(file)
    hasil: tipe_tabel = {}
    for id_str in data_mentah:
        hasil[int(id_str)] = data_mentah[id_str]
    return hasil


daftar_transaksi: tipe_tabel = muat_data()


def ambil_semua_data() -> tipe_tabel:
    return daftar_transaksi


def cari_data_id(id_transaksi: int) -> tuple[tipe_rincian | None, str]:
    if id_transaksi not in daftar_transaksi:
        return None, f"Transaksi dengan ID {id_transaksi} tidak ditemukan."
    return daftar_transaksi[id_transaksi], "Data ditemukan."


def ambil_persen_order(id_kategori_order: int) -> dict[str, float]:
    hasil: dict[str, float] = {}
    semua_po = persentase_order_core.ambil_semua_data()
    semua_kp = kategori_persentase_core.ambil_semua_data()

    for row in semua_po.values():
        if int(row["id_kategori_order"]) == id_kategori_order:
            id_kp = int(row["id_kategori_persentase"])
            if id_kp in semua_kp:
                kp = semua_kp[id_kp]
                hasil[str(kp["kategori"])] = float(kp["persen"])
    return hasil


def hitung_harga_jual(id_layanan: int, id_kategori_order: int) -> int:
    semua_lay = layanan_core.ambil_semua_data()
    harga_dasar = int(semua_lay[id_layanan]["harga_dasar"])
    persen_aktif = ambil_persen_order(id_kategori_order)

    total_markup = (
        persen_aktif.get("Target Profit", 0.0)
        + persen_aktif.get("Biaya Tenaga Kerja", 0.0)
        + persen_aktif.get("Biaya Operasional", 0.0)
        + persen_aktif.get("Komisi Order Online", 0.0)
    )
    return round(harga_dasar * (1 + total_markup / 100))


def hitung_ringkasan_tagihan(keranjang: list[dict], id_kategori_order: int) -> dict[str, int]:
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


def tambah_transaksi(
    id_user: int,
    id_kategori_order: int,
    keranjang: list[dict],
    tagihan: dict[str, int],
    id_metode_pembayaran: int,
    uang: int,
) -> tuple[bool, str, int]:
    if id_user not in user_core.ambil_semua_data():
        return False, "Gagal Transaksi: ID User tidak valid.", 0
    if id_kategori_order not in kategori_order_core.ambil_semua_data():
        return False, "Gagal Transaksi: ID Kategori Order tidak valid.", 0
    if id_metode_pembayaran not in metode_pembayaran_core.ambil_semua_data():
        return False, "Gagal Transaksi: ID Metode Pembayaran tidak valid.", 0
    if not keranjang:
        return False, "Gagal Transaksi: Keranjang layanan kosong.", 0

    total_bayar = tagihan["total_bayar"]
    if uang < total_bayar:
        return False, "Gagal Transaksi: Uang pembayaran kurang dari total bayar.", 0

    kembali = uang - total_bayar
    beban_persen = float(metode_pembayaran_core.ambil_semua_data()[id_metode_pembayaran]["beban_persen"])
    laba_kotor = round(total_bayar - (beban_persen * total_bayar / 100), 2)

    id_tr_baru: int = 1 if not daftar_transaksi else max(daftar_transaksi.keys()) + 1
    ket_order = str(kategori_order_core.ambil_semua_data()[id_kategori_order]["keterangan"])
    kode_order = "".join([kata[0].upper() for kata in ket_order.split()])
    sekarang = datetime.now()
    no_transaksi = f"TR-{kode_order}-{sekarang.strftime('%Y%m%d')}-{id_tr_baru:03d}"

    daftar_transaksi[id_tr_baru] = {
        "no_transaksi": no_transaksi,
        "tanggal": sekarang.strftime("%Y-%m-%d"),
        "waktu": sekarang.strftime("%H:%M:%S"),
        "id_user": id_user,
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
    simpan_data(daftar_transaksi)

    for item in keranjang:
        transaksi_detail_core.tambah_detail_transaksi(
            id_transaksi=id_tr_baru,
            id_layanan=int(item["id_layanan"]),
            harga_jual=int(item["harga_jual"]),
            qty=item["qty"],
            sub_total=int(item["sub_total"]),
        )

    return True, f"Transaksi {no_transaksi} berhasil disimpan.", id_tr_baru


def hapus_transaksi(id_transaksi: int) -> tuple[bool, str]:
    if id_transaksi not in daftar_transaksi:
        return False, f"Gagal Hapus: Transaksi dengan ID {id_transaksi} tidak ditemukan."
    no_tr = str(daftar_transaksi[id_transaksi]["no_transaksi"])
    del daftar_transaksi[id_transaksi]
    simpan_data(daftar_transaksi)
    transaksi_detail_core.hapus_detail_by_transaksi(id_transaksi)
    return True, f"Transaksi {no_tr} beserta rinciannya berhasil dihapus."