import json
import os


tipe_rincian = dict[str, int | float | str | bool]
tipe_tabel = dict[int, tipe_rincian]

FILE_JSON: str = "data/kategori.json"

DATA_AWAL: tipe_tabel = {1: {'nama_kategori': 'Cuci Kiloan', 'is_layanan': True}, 2: {'nama_kategori': 'Cuci Satuan', 'is_layanan': True}, 3: {'nama_kategori': 'Dry Clean', 'is_layanan': True}, 4: {'nama_kategori': 'Tambahan', 'is_layanan': False}}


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


daftar_kategori: tipe_tabel = muat_data()


def ambil_semua_data() -> tipe_tabel:
    return daftar_kategori


def cari_data_id(id_data: int) -> tuple[tipe_rincian | None, str]:
    if id_data not in daftar_kategori:
        return None, f"Kategori dengan ID {id_data} tidak ditemukan."
    return daftar_kategori[id_data], "Data ditemukan."


def cari_data_nama(kata_kunci: str) -> tuple[tipe_tabel, str]:
    hasil: tipe_tabel = {}
    kata_bersih: str = kata_kunci.strip().lower()
    if not kata_bersih:
        return {}, "Periksa kembali input Anda, tidak boleh kosong."
    for id_item, info in daftar_kategori.items():
        if kata_bersih in str(info["nama_kategori"]).lower():
            hasil[id_item] = info
    if not hasil:
        return {}, f"Kategori dengan kata kunci '{kata_kunci}' tidak ditemukan."
    return hasil, "Data ditemukan."


def tambah_data(nama_kategori: str, is_layanan: bool) -> tuple[bool, str]:
    nama_kategori_bersih: str = nama_kategori.strip()
    if not nama_kategori_bersih:
        return False, "Gagal Tambah: Nama Kategori tidak boleh kosong."
    for info in daftar_kategori.values():
        if str(info["nama_kategori"]).lower() == nama_kategori_bersih.lower():
            return False, f"Gagal Tambah: Kategori {nama_kategori_bersih} sudah terdaftar."

    id_baru: int = 1 if not daftar_kategori else max(daftar_kategori.keys()) + 1
    daftar_kategori[id_baru] = {
        "nama_kategori": nama_kategori_bersih,
        "is_layanan": is_layanan
    }
    simpan_data(daftar_kategori)
    return True, f"Kategori berhasil ditambahkan dengan ID {id_baru}."


def ubah_data(id_data: int, nama_kategori_baru: str, is_layanan_baru: bool) -> tuple[bool, str]:
    if id_data not in daftar_kategori:
        return False, f"Gagal Ubah: Kategori dengan ID {id_data} tidak ditemukan."
    nama_kategori_bersih: str = nama_kategori_baru.strip()
    if not nama_kategori_bersih:
        return False, "Gagal Ubah: Nama Kategori tidak boleh kosong."
    for id_item, info in daftar_kategori.items():
        if id_item != id_data and str(info["nama_kategori"]).lower() == nama_kategori_bersih.lower():
            return False, f"Gagal Ubah: {nama_kategori_bersih} sudah digunakan oleh ID {id_item}."

    daftar_kategori[id_data]["nama_kategori"] = nama_kategori_bersih
    daftar_kategori[id_data]["is_layanan"] = is_layanan_baru
    simpan_data(daftar_kategori)
    return True, f"Kategori dengan ID {id_data} berhasil diperbarui."


def hapus_data(id_data: int) -> tuple[bool, str]:
    if id_data not in daftar_kategori:
        return False, f"Gagal Hapus: Kategori dengan ID {id_data} tidak ditemukan."
    del daftar_kategori[id_data]
    simpan_data(daftar_kategori)
    return True, f"Kategori ID {id_data} berhasil dihapus."