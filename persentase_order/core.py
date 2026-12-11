import json
import os
from kategori_order import core as kategori_order_core
from kategori_persentase import core as kategori_persentase_core

tipe_rincian = dict[str, int | float | str | bool]
tipe_tabel = dict[int, tipe_rincian]

FILE_JSON: str = "data/persentase_order.json"

DATA_AWAL: tipe_tabel = {1: {'id_kategori_order': 1, 'id_kategori_persentase': 1}, 2: {'id_kategori_order': 1, 'id_kategori_persentase': 2}, 3: {'id_kategori_order': 1, 'id_kategori_persentase': 3}, 4: {'id_kategori_order': 1, 'id_kategori_persentase': 5}, 5: {'id_kategori_order': 1, 'id_kategori_persentase': 6}, 6: {'id_kategori_order': 2, 'id_kategori_persentase': 1}, 7: {'id_kategori_order': 2, 'id_kategori_persentase': 2}, 8: {'id_kategori_order': 2, 'id_kategori_persentase': 3}, 9: {'id_kategori_order': 2, 'id_kategori_persentase': 6}, 10: {'id_kategori_order': 3, 'id_kategori_persentase': 1}, 11: {'id_kategori_order': 3, 'id_kategori_persentase': 2}, 12: {'id_kategori_order': 3, 'id_kategori_persentase': 3}, 13: {'id_kategori_order': 3, 'id_kategori_persentase': 4}, 14: {'id_kategori_order': 3, 'id_kategori_persentase': 6}}


def simpan_data(data: tipe_tabel) -> None:
    os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
    with open(FILE_JSON, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def muat_data() -> tipe_tabel:
    if not os.path.exists(FILE_JSON):
        simpan_data(DATA_AWAL)
        return dict(DATA_AWAL)
    with open(FILE_JSON, "r", encoding="utf-8") as file:
        data_mentah: dict[str, tipe_rincian] = json.load(file)
    hasil: tipe_tabel = {}
    for id_str in data_mentah:
        hasil[int(id_str)] = data_mentah[id_str]
    return hasil


daftar_persentase_order: tipe_tabel = muat_data()


def ambil_semua_data() -> tipe_tabel:
    return daftar_persentase_order


def cari_data_id(id_data: int) -> tuple[tipe_rincian | None, str]:
    if id_data not in daftar_persentase_order:
        return None, f"Persentase Order dengan ID {id_data} tidak ditemukan."
    return daftar_persentase_order[id_data], "Data ditemukan."


def tambah_data(id_kategori_order: int, id_kategori_persentase: int) -> tuple[bool, str]:
    if id_kategori_order not in kategori_order_core.ambil_semua_data():
        return False, f"Gagal Tambah: ID Kategori Order ({id_kategori_order}) tidak ditemukan."
    if id_kategori_persentase not in kategori_persentase_core.ambil_semua_data():
        return False, f"Gagal Tambah: ID Kategori Persentase ({id_kategori_persentase}) tidak ditemukan."
    for info in daftar_persentase_order.values():
        if info["id_kategori_order"] == id_kategori_order and info["id_kategori_persentase"] == id_kategori_persentase:
            return False, "Gagal Tambah: Kombinasi Kategori Order dan Persentase sudah ada."

    id_baru: int = 1 if not daftar_persentase_order else max(daftar_persentase_order.keys()) + 1
    daftar_persentase_order[id_baru] = {
        "id_kategori_order": id_kategori_order,
        "id_kategori_persentase": id_kategori_persentase
    }
    simpan_data(daftar_persentase_order)
    return True, f"Persentase Order berhasil ditambahkan dengan ID {id_baru}."


def ubah_data(id_data: int, id_kategori_order_baru: int, id_kategori_persentase_baru: int) -> tuple[bool, str]:
    if id_data not in daftar_persentase_order:
        return False, f"Gagal Ubah: Persentase Order dengan ID {id_data} tidak ditemukan."
    if id_kategori_order_baru not in kategori_order_core.ambil_semua_data():
        return False, f"Gagal Ubah: ID Kategori Order ({id_kategori_order_baru}) tidak ditemukan."
    if id_kategori_persentase_baru not in kategori_persentase_core.ambil_semua_data():
        return False, f"Gagal Ubah: ID Kategori Persentase ({id_kategori_persentase_baru}) tidak ditemukan."

    daftar_persentase_order[id_data]["id_kategori_order"] = id_kategori_order_baru
    daftar_persentase_order[id_data]["id_kategori_persentase"] = id_kategori_persentase_baru
    simpan_data(daftar_persentase_order)
    return True, f"Persentase Order dengan ID {id_data} berhasil diperbarui."


def hapus_data(id_data: int) -> tuple[bool, str]:
    if id_data not in daftar_persentase_order:
        return False, f"Gagal Hapus: Persentase Order dengan ID {id_data} tidak ditemukan."
    del daftar_persentase_order[id_data]
    simpan_data(daftar_persentase_order)
    return True, f"Persentase Order ID {id_data} berhasil dihapus."