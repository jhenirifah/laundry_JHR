import json
import os
from role import core as role_core

tipe_rincian = dict[str, int | float | str | bool]
tipe_tabel = dict[int, tipe_rincian]

FILE_JSON: str = "data/user.json"

DATA_AWAL: tipe_tabel = {1: {'id_role': 1, 'username': 'admin', 'password': 'admin', 'nama': 'Jheni'}, 2: {'id_role': 2, 'username': 'kasir01', 'password': 'kasir01', 'nama': 'Halda'}, 3: {'id_role': 2, 'username': 'kasir02', 'password': 'kasir02', 'nama': 'Rifti'}}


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


daftar_user: tipe_tabel = muat_data()


def ambil_semua_data() -> tipe_tabel:
    return daftar_user


def cari_data_id(id_data: int) -> tuple[tipe_rincian | None, str]:
    if id_data not in daftar_user:
        return None, f"User dengan ID {id_data} tidak ditemukan."
    return daftar_user[id_data], "Data ditemukan."


def cari_data_nama(kata_kunci: str) -> tuple[tipe_tabel, str]:
    hasil: tipe_tabel = {}
    kata_bersih: str = kata_kunci.strip().lower()
    if not kata_bersih:
        return {}, "Periksa kembali input Anda, tidak boleh kosong."
    for id_item, info in daftar_user.items():
        if kata_bersih in str(info["username"]).lower():
            hasil[id_item] = info
    if not hasil:
        return {}, f"User dengan kata kunci '{kata_kunci}' tidak ditemukan."
    return hasil, "Data ditemukan."


def tambah_data(id_role: int, username: str, password: str, nama: str) -> tuple[bool, str]:
    if id_role not in role_core.ambil_semua_data():
        return False, f"Gagal Tambah: ID Role ({id_role}) tidak ditemukan."
    username_bersih: str = username.strip()
    if not username_bersih:
        return False, "Gagal Tambah: Username tidak boleh kosong."
    password_bersih: str = password.strip()
    if not password_bersih:
        return False, "Gagal Tambah: Password tidak boleh kosong."
    nama_bersih: str = nama.strip()
    if not nama_bersih:
        return False, "Gagal Tambah: Nama Lengkap tidak boleh kosong."
    for info in daftar_user.values():
        if str(info["username"]).lower() == username_bersih.lower():
            return False, f"Gagal Tambah: User {username_bersih} sudah terdaftar."

    id_baru: int = 1 if not daftar_user else max(daftar_user.keys()) + 1
    daftar_user[id_baru] = {
        "id_role": id_role,
        "username": username_bersih,
        "password": password_bersih,
        "nama": nama_bersih
    }
    simpan_data(daftar_user)
    return True, f"User berhasil ditambahkan dengan ID {id_baru}."


def ubah_data(id_data: int, id_role_baru: int, username_baru: str, password_baru: str, nama_baru: str) -> tuple[bool, str]:
    if id_data not in daftar_user:
        return False, f"Gagal Ubah: User dengan ID {id_data} tidak ditemukan."
    if id_role_baru not in role_core.ambil_semua_data():
        return False, f"Gagal Ubah: ID Role ({id_role_baru}) tidak ditemukan."
    username_bersih: str = username_baru.strip()
    if not username_bersih:
        return False, "Gagal Ubah: Username tidak boleh kosong."
    password_bersih: str = password_baru.strip()
    if not password_bersih:
        return False, "Gagal Ubah: Password tidak boleh kosong."
    nama_bersih: str = nama_baru.strip()
    if not nama_bersih:
        return False, "Gagal Ubah: Nama Lengkap tidak boleh kosong."
    for id_item, info in daftar_user.items():
        if id_item != id_data and str(info["username"]).lower() == username_bersih.lower():
            return False, f"Gagal Ubah: {username_bersih} sudah digunakan oleh ID {id_item}."

    daftar_user[id_data]["id_role"] = id_role_baru
    daftar_user[id_data]["username"] = username_bersih
    daftar_user[id_data]["password"] = password_bersih
    daftar_user[id_data]["nama"] = nama_bersih
    simpan_data(daftar_user)
    return True, f"User dengan ID {id_data} berhasil diperbarui."


def hapus_data(id_data: int) -> tuple[bool, str]:
    if id_data not in daftar_user:
        return False, f"Gagal Hapus: User dengan ID {id_data} tidak ditemukan."
    del daftar_user[id_data]
    simpan_data(daftar_user)
    return True, f"User ID {id_data} berhasil dihapus."