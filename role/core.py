import json
import os


tipe_rincian = dict[str, int | float | str | bool]
tipe_tabel = dict[int, tipe_rincian]

FILE_JSON: str = "data/role.json"

DATA_AWAL: tipe_tabel = {1: {'nama_role': 'admin'}, 2: {'nama_role': 'kasir'}}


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


daftar_role: tipe_tabel = muat_data()


def ambil_semua_data() -> tipe_tabel:
    return daftar_role


def cari_data_id(id_data: int) -> tuple[tipe_rincian | None, str]:
    if id_data not in daftar_role:
        return None, f"Role dengan ID {id_data} tidak ditemukan."
    return daftar_role[id_data], "Data ditemukan."


def cari_data_nama(kata_kunci: str) -> tuple[tipe_tabel, str]:
    hasil: tipe_tabel = {}
    kata_bersih: str = kata_kunci.strip().lower()
    if not kata_bersih:
        return {}, "Periksa kembali input Anda, tidak boleh kosong."
    for id_item, info in daftar_role.items():
        if kata_bersih in str(info["nama_role"]).lower():
            hasil[id_item] = info
    if not hasil:
        return {}, f"Role dengan kata kunci '{kata_kunci}' tidak ditemukan."
    return hasil, "Data ditemukan."


def tambah_data(nama_role: str) -> tuple[bool, str]:
    nama_role_bersih: str = nama_role.strip()
    if not nama_role_bersih:
        return False, "Gagal Tambah: Nama Role tidak boleh kosong."
    for info in daftar_role.values():
        if str(info["nama_role"]).lower() == nama_role_bersih.lower():
            return False, f"Gagal Tambah: Role {nama_role_bersih} sudah terdaftar."

    id_baru: int = 1 if not daftar_role else max(daftar_role.keys()) + 1
    daftar_role[id_baru] = {
        "nama_role": nama_role_bersih
    }
    simpan_data(daftar_role)
    return True, f"Role berhasil ditambahkan dengan ID {id_baru}."


def ubah_data(id_data: int, nama_role_baru: str) -> tuple[bool, str]:
    if id_data not in daftar_role:
        return False, f"Gagal Ubah: Role dengan ID {id_data} tidak ditemukan."
    nama_role_bersih: str = nama_role_baru.strip()
    if not nama_role_bersih:
        return False, "Gagal Ubah: Nama Role tidak boleh kosong."
    for id_item, info in daftar_role.items():
        if id_item != id_data and str(info["nama_role"]).lower() == nama_role_bersih.lower():
            return False, f"Gagal Ubah: {nama_role_bersih} sudah digunakan oleh ID {id_item}."

    daftar_role[id_data]["nama_role"] = nama_role_bersih
    simpan_data(daftar_role)
    return True, f"Role dengan ID {id_data} berhasil diperbarui."


def hapus_data(id_data: int) -> tuple[bool, str]:
    if id_data not in daftar_role:
        return False, f"Gagal Hapus: Role dengan ID {id_data} tidak ditemukan."
    del daftar_role[id_data]
    simpan_data(daftar_role)
    return True, f"Role ID {id_data} berhasil dihapus."