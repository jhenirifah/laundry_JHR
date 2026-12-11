import json
import os


tipe_rincian = dict[str, int | float | str | bool]
tipe_tabel = dict[int, tipe_rincian]

FILE_JSON: str = "data/kategori_perhitungan.json"

DATA_AWAL: tipe_tabel = {1: {'keterangan': 'Harga Dasar'}, 2: {'keterangan': 'Markup Channel'}, 3: {'keterangan': 'Struk Subtotal'}, 4: {'keterangan': 'Struk Pajak'}}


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


daftar_kategori_perhitungan: tipe_tabel = muat_data()


def ambil_semua_data() -> tipe_tabel:
    return daftar_kategori_perhitungan


def cari_data_id(id_data: int) -> tuple[tipe_rincian | None, str]:
    if id_data not in daftar_kategori_perhitungan:
        return None, f"Kategori Perhitungan dengan ID {id_data} tidak ditemukan."
    return daftar_kategori_perhitungan[id_data], "Data ditemukan."


def cari_data_nama(kata_kunci: str) -> tuple[tipe_tabel, str]:
    hasil: tipe_tabel = {}
    kata_bersih: str = kata_kunci.strip().lower()
    if not kata_bersih:
        return {}, "Periksa kembali input Anda, tidak boleh kosong."
    for id_item, info in daftar_kategori_perhitungan.items():
        if kata_bersih in str(info["keterangan"]).lower():
            hasil[id_item] = info
    if not hasil:
        return {}, f"Kategori Perhitungan dengan kata kunci '{kata_kunci}' tidak ditemukan."
    return hasil, "Data ditemukan."


def tambah_data(keterangan: str) -> tuple[bool, str]:
    keterangan_bersih: str = keterangan.strip()
    if not keterangan_bersih:
        return False, "Gagal Tambah: Keterangan tidak boleh kosong."
    for info in daftar_kategori_perhitungan.values():
        if str(info["keterangan"]).lower() == keterangan_bersih.lower():
            return False, f"Gagal Tambah: Kategori Perhitungan {keterangan_bersih} sudah terdaftar."

    id_baru: int = 1 if not daftar_kategori_perhitungan else max(daftar_kategori_perhitungan.keys()) + 1
    daftar_kategori_perhitungan[id_baru] = {
        "keterangan": keterangan_bersih
    }
    simpan_data(daftar_kategori_perhitungan)
    return True, f"Kategori Perhitungan berhasil ditambahkan dengan ID {id_baru}."


def ubah_data(id_data: int, keterangan_baru: str) -> tuple[bool, str]:
    if id_data not in daftar_kategori_perhitungan:
        return False, f"Gagal Ubah: Kategori Perhitungan dengan ID {id_data} tidak ditemukan."
    keterangan_bersih: str = keterangan_baru.strip()
    if not keterangan_bersih:
        return False, "Gagal Ubah: Keterangan tidak boleh kosong."
    for id_item, info in daftar_kategori_perhitungan.items():
        if id_item != id_data and str(info["keterangan"]).lower() == keterangan_bersih.lower():
            return False, f"Gagal Ubah: {keterangan_bersih} sudah digunakan oleh ID {id_item}."

    daftar_kategori_perhitungan[id_data]["keterangan"] = keterangan_bersih
    simpan_data(daftar_kategori_perhitungan)
    return True, f"Kategori Perhitungan dengan ID {id_data} berhasil diperbarui."


def hapus_data(id_data: int) -> tuple[bool, str]:
    if id_data not in daftar_kategori_perhitungan:
        return False, f"Gagal Hapus: Kategori Perhitungan dengan ID {id_data} tidak ditemukan."
    del daftar_kategori_perhitungan[id_data]
    simpan_data(daftar_kategori_perhitungan)
    return True, f"Kategori Perhitungan ID {id_data} berhasil dihapus."