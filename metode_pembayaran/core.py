import json
import os


tipe_rincian = dict[str, int | float | str | bool]
tipe_tabel = dict[int, tipe_rincian]

FILE_JSON: str = "data/metode_pembayaran.json"

DATA_AWAL: tipe_tabel = {1: {'keterangan': 'Tunai', 'beban_persen': 0.0}, 2: {'keterangan': 'Qris', 'beban_persen': 0.7}, 3: {'keterangan': 'Kartu Debit', 'beban_persen': 1.0}, 4: {'keterangan': 'Kartu Kredit', 'beban_persen': 2.0}, 5: {'keterangan': 'Transfer', 'beban_persen': 0.0}, 6: {'keterangan': 'E-Wallet', 'beban_persen': 0.7}}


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


daftar_metode_pembayaran: tipe_tabel = muat_data()


def ambil_semua_data() -> tipe_tabel:
    return daftar_metode_pembayaran


def cari_data_id(id_data: int) -> tuple[tipe_rincian | None, str]:
    if id_data not in daftar_metode_pembayaran:
        return None, f"Metode Pembayaran dengan ID {id_data} tidak ditemukan."
    return daftar_metode_pembayaran[id_data], "Data ditemukan."


def cari_data_nama(kata_kunci: str) -> tuple[tipe_tabel, str]:
    hasil: tipe_tabel = {}
    kata_bersih: str = kata_kunci.strip().lower()
    if not kata_bersih:
        return {}, "Periksa kembali input Anda, tidak boleh kosong."
    for id_item, info in daftar_metode_pembayaran.items():
        if kata_bersih in str(info["keterangan"]).lower():
            hasil[id_item] = info
    if not hasil:
        return {}, f"Metode Pembayaran dengan kata kunci '{kata_kunci}' tidak ditemukan."
    return hasil, "Data ditemukan."


def tambah_data(keterangan: str, beban_persen: float) -> tuple[bool, str]:
    keterangan_bersih: str = keterangan.strip()
    if not keterangan_bersih:
        return False, "Gagal Tambah: Metode Pembayaran tidak boleh kosong."
    if beban_persen < 0:
        return False, "Gagal Tambah: Beban Persen (%) tidak boleh negatif."
    for info in daftar_metode_pembayaran.values():
        if str(info["keterangan"]).lower() == keterangan_bersih.lower():
            return False, f"Gagal Tambah: Metode Pembayaran {keterangan_bersih} sudah terdaftar."

    id_baru: int = 1 if not daftar_metode_pembayaran else max(daftar_metode_pembayaran.keys()) + 1
    daftar_metode_pembayaran[id_baru] = {
        "keterangan": keterangan_bersih,
        "beban_persen": beban_persen
    }
    simpan_data(daftar_metode_pembayaran)
    return True, f"Metode Pembayaran berhasil ditambahkan dengan ID {id_baru}."


def ubah_data(id_data: int, keterangan_baru: str, beban_persen_baru: float) -> tuple[bool, str]:
    if id_data not in daftar_metode_pembayaran:
        return False, f"Gagal Ubah: Metode Pembayaran dengan ID {id_data} tidak ditemukan."
    keterangan_bersih: str = keterangan_baru.strip()
    if not keterangan_bersih:
        return False, "Gagal Ubah: Metode Pembayaran tidak boleh kosong."
    if beban_persen_baru < 0:
        return False, "Gagal Ubah: Beban Persen (%) tidak boleh negatif."
    for id_item, info in daftar_metode_pembayaran.items():
        if id_item != id_data and str(info["keterangan"]).lower() == keterangan_bersih.lower():
            return False, f"Gagal Ubah: {keterangan_bersih} sudah digunakan oleh ID {id_item}."

    daftar_metode_pembayaran[id_data]["keterangan"] = keterangan_bersih
    daftar_metode_pembayaran[id_data]["beban_persen"] = beban_persen_baru
    simpan_data(daftar_metode_pembayaran)
    return True, f"Metode Pembayaran dengan ID {id_data} berhasil diperbarui."


def hapus_data(id_data: int) -> tuple[bool, str]:
    if id_data not in daftar_metode_pembayaran:
        return False, f"Gagal Hapus: Metode Pembayaran dengan ID {id_data} tidak ditemukan."
    del daftar_metode_pembayaran[id_data]
    simpan_data(daftar_metode_pembayaran)
    return True, f"Metode Pembayaran ID {id_data} berhasil dihapus."