import json
import os
from layanan import core as layanan_core

tipe_rincian = dict[str, int | float]
tipe_tabel = dict[int, tipe_rincian]

FILE_JSON: str = "data/transaksi_detail.json"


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


daftar_transaksi_detail: tipe_tabel = muat_data()


def ambil_semua_data() -> tipe_tabel:
    return daftar_transaksi_detail


def ambil_detail_by_transaksi(id_transaksi: int) -> tipe_tabel:
    hasil: tipe_tabel = {}
    for id_det, info in daftar_transaksi_detail.items():
        if int(info["id_transaksi"]) == id_transaksi:
            hasil[id_det] = info
    return hasil


def tambah_detail_transaksi(
    id_transaksi: int,
    id_layanan: int,
    harga_jual: int,
    qty: int | float,
    sub_total: int,
) -> int:
    id_baru: int = 1 if not daftar_transaksi_detail else max(daftar_transaksi_detail.keys()) + 1
    daftar_transaksi_detail[id_baru] = {
        "id_transaksi": id_transaksi,
        "id_layanan": id_layanan,
        "harga_jual": harga_jual,
        "qty": qty,
        "sub_total": sub_total,
    }
    simpan_data(daftar_transaksi_detail)
    return id_baru


def hapus_detail_by_transaksi(id_transaksi: int) -> None:
    id_hapus_list = [
        id_det for id_det, info in daftar_transaksi_detail.items()
        if int(info["id_transaksi"]) == id_transaksi
    ]
    for id_det in id_hapus_list:
        del daftar_transaksi_detail[id_det]
    simpan_data(daftar_transaksi_detail)