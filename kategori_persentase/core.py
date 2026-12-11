import json
import os
from kategori_perhitungan import core as kategori_perhitungan_core

tipe_rincian = dict[str, int | float | str | bool]
tipe_tabel = dict[int, tipe_rincian]

FILE_JSON: str = "data/kategori_persentase.json"

DATA_AWAL: tipe_tabel = {1: {'id_kategori_perhitungan': 1, 'kategori': 'Target Profit', 'persen': 22.5}, 2: {'id_kategori_perhitungan': 1, 'kategori': 'Biaya Tenaga Kerja', 'persen': 12.5}, 3: {'id_kategori_perhitungan': 1, 'kategori': 'Biaya Operasional', 'persen': 15.0}, 4: {'id_kategori_perhitungan': 2, 'kategori': 'Komisi Order Online', 'persen': 10.0}, 5: {'id_kategori_perhitungan': 3, 'kategori': 'Biaya Layanan', 'persen': 5.0}, 6: {'id_kategori_perhitungan': 4, 'kategori': 'Pajak Layanan', 'persen': 10.0}}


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


daftar_kategori_persentase: tipe_tabel = muat_data()


def ambil_semua_data() -> tipe_tabel:
    return daftar_kategori_persentase


def cari_data_id(id_data: int) -> tuple[tipe_rincian | None, str]:
    if id_data not in daftar_kategori_persentase:
        return None, f"Kategori Persentase dengan ID {id_data} tidak ditemukan."
    return daftar_kategori_persentase[id_data], "Data ditemukan."


def cari_data_nama(kata_kunci: str) -> tuple[tipe_tabel, str]:
    hasil: tipe_tabel = {}
    kata_bersih: str = kata_kunci.strip().lower()
    if not kata_bersih:
        return {}, "Periksa kembali input Anda, tidak boleh kosong."
    for id_item, info in daftar_kategori_persentase.items():
        if kata_bersih in str(info["kategori"]).lower():
            hasil[id_item] = info
    if not hasil:
        return {}, f"Kategori Persentase dengan kata kunci '{kata_kunci}' tidak ditemukan."
    return hasil, "Data ditemukan."


def tambah_data(id_kategori_perhitungan: int, kategori: str, persen: float) -> tuple[bool, str]:
    if id_kategori_perhitungan not in kategori_perhitungan_core.ambil_semua_data():
        return False, f"Gagal Tambah: ID Kategori Perhitungan ({id_kategori_perhitungan}) tidak ditemukan."
    kategori_bersih: str = kategori.strip()
    if not kategori_bersih:
        return False, "Gagal Tambah: Nama Persentase tidak boleh kosong."
    if persen < 0:
        return False, "Gagal Tambah: Besaran Persen (%) tidak boleh negatif."
    for info in daftar_kategori_persentase.values():
        if str(info["kategori"]).lower() == kategori_bersih.lower():
            return False, f"Gagal Tambah: Kategori Persentase {kategori_bersih} sudah terdaftar."

    id_baru: int = 1 if not daftar_kategori_persentase else max(daftar_kategori_persentase.keys()) + 1
    daftar_kategori_persentase[id_baru] = {
        "id_kategori_perhitungan": id_kategori_perhitungan,
        "kategori": kategori_bersih,
        "persen": persen
    }
    simpan_data(daftar_kategori_persentase)
    return True, f"Kategori Persentase berhasil ditambahkan dengan ID {id_baru}."


def ubah_data(id_data: int, id_kategori_perhitungan_baru: int, kategori_baru: str, persen_baru: float) -> tuple[bool, str]:
    if id_data not in daftar_kategori_persentase:
        return False, f"Gagal Ubah: Kategori Persentase dengan ID {id_data} tidak ditemukan."
    if id_kategori_perhitungan_baru not in kategori_perhitungan_core.ambil_semua_data():
        return False, f"Gagal Ubah: ID Kategori Perhitungan ({id_kategori_perhitungan_baru}) tidak ditemukan."
    kategori_bersih: str = kategori_baru.strip()
    if not kategori_bersih:
        return False, "Gagal Ubah: Nama Persentase tidak boleh kosong."
    if persen_baru < 0:
        return False, "Gagal Ubah: Besaran Persen (%) tidak boleh negatif."
    for id_item, info in daftar_kategori_persentase.items():
        if id_item != id_data and str(info["kategori"]).lower() == kategori_bersih.lower():
            return False, f"Gagal Ubah: {kategori_bersih} sudah digunakan oleh ID {id_item}."

    daftar_kategori_persentase[id_data]["id_kategori_perhitungan"] = id_kategori_perhitungan_baru
    daftar_kategori_persentase[id_data]["kategori"] = kategori_bersih
    daftar_kategori_persentase[id_data]["persen"] = persen_baru
    simpan_data(daftar_kategori_persentase)
    return True, f"Kategori Persentase dengan ID {id_data} berhasil diperbarui."


def hapus_data(id_data: int) -> tuple[bool, str]:
    if id_data not in daftar_kategori_persentase:
        return False, f"Gagal Hapus: Kategori Persentase dengan ID {id_data} tidak ditemukan."
    del daftar_kategori_persentase[id_data]
    simpan_data(daftar_kategori_persentase)
    return True, f"Kategori Persentase ID {id_data} berhasil dihapus."