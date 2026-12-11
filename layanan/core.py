import json
import os
from kategori import core as kategori_core

tipe_rincian = dict[str, int | float | str | bool]
tipe_tabel = dict[int, tipe_rincian]

FILE_JSON: str = "data/layanan.json"

DATA_AWAL: tipe_tabel = {1: {'id_kategori': 1, 'nama_layanan': 'Cuci Kering Kiloan', 'deskripsi': 'Cuci dan kering pakaian harian (per kg)', 'harga_dasar': 3000, 'satuan': 'kg', 'recommended': False, 'best_seller': True, 'express': True, 'active': True}, 2: {'id_kategori': 1, 'nama_layanan': 'Cuci Setrika Kiloan', 'deskripsi': 'Cuci, kering, dan setrika rapi siap pakai (per kg)', 'harga_dasar': 4000, 'satuan': 'kg', 'recommended': True, 'best_seller': True, 'express': True, 'active': True}, 3: {'id_kategori': 1, 'nama_layanan': 'Setrika Saja Kiloan', 'deskripsi': 'Setrika pakaian yang sudah bersih (per kg)', 'harga_dasar': 2600, 'satuan': 'kg', 'recommended': False, 'best_seller': False, 'express': True, 'active': True}, 4: {'id_kategori': 2, 'nama_layanan': 'Cuci Bedcover', 'deskripsi': 'Cuci bedcover single atau double (per pcs)', 'harga_dasar': 20000, 'satuan': 'pcs', 'recommended': False, 'best_seller': False, 'express': False, 'active': True}, 5: {'id_kategori': 2, 'nama_layanan': 'Cuci Selimut', 'deskripsi': 'Cuci selimut tebal atau tipis (per pcs)', 'harga_dasar': 12000, 'satuan': 'pcs', 'recommended': False, 'best_seller': False, 'express': False, 'active': True}, 6: {'id_kategori': 2, 'nama_layanan': 'Cuci Sepatu', 'deskripsi': 'Cuci sepatu sneakers luar dalam (per pasang)', 'harga_dasar': 16000, 'satuan': 'pasang', 'recommended': True, 'best_seller': False, 'express': False, 'active': True}, 7: {'id_kategori': 3, 'nama_layanan': 'Dry Clean Jas', 'deskripsi': 'Dry clean jas dengan finishing rapi (per pcs)', 'harga_dasar': 24000, 'satuan': 'pcs', 'recommended': False, 'best_seller': True, 'express': True, 'active': True}, 8: {'id_kategori': 3, 'nama_layanan': 'Dry Clean Gaun', 'deskripsi': 'Dry clean gaun pesta bahan halus (per pcs)', 'harga_dasar': 30000, 'satuan': 'pcs', 'recommended': True, 'best_seller': False, 'express': False, 'active': True}, 9: {'id_kategori': 4, 'nama_layanan': 'Parfum Premium', 'deskripsi': 'Tambahan parfum premium satu order', 'harga_dasar': 2000, 'satuan': 'order', 'recommended': False, 'best_seller': False, 'express': False, 'active': True}, 10: {'id_kategori': 4, 'nama_layanan': 'Pelembut Ekstra', 'deskripsi': 'Tambahan pelembut pakaian ekstra satu order', 'harga_dasar': 1000, 'satuan': 'order', 'recommended': False, 'best_seller': False, 'express': False, 'active': False}}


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


daftar_layanan: tipe_tabel = muat_data()


def ambil_semua_data() -> tipe_tabel:
    return daftar_layanan


def cari_data_id(id_data: int) -> tuple[tipe_rincian | None, str]:
    if id_data not in daftar_layanan:
        return None, f"Layanan dengan ID {id_data} tidak ditemukan."
    return daftar_layanan[id_data], "Data ditemukan."


def cari_data_nama(kata_kunci: str) -> tuple[tipe_tabel, str]:
    hasil: tipe_tabel = {}
    kata_bersih: str = kata_kunci.strip().lower()
    if not kata_bersih:
        return {}, "Periksa kembali input Anda, tidak boleh kosong."
    for id_item, info in daftar_layanan.items():
        if kata_bersih in str(info["nama_layanan"]).lower():
            hasil[id_item] = info
    if not hasil:
        return {}, f"Layanan dengan kata kunci '{kata_kunci}' tidak ditemukan."
    return hasil, "Data ditemukan."


def tambah_data(id_kategori: int, nama_layanan: str, deskripsi: str, harga_dasar: int, satuan: str, recommended: bool, best_seller: bool, express: bool, active: bool) -> tuple[bool, str]:
    if id_kategori not in kategori_core.ambil_semua_data():
        return False, f"Gagal Tambah: ID Kategori ({id_kategori}) tidak ditemukan."
    nama_layanan_bersih: str = nama_layanan.strip()
    if not nama_layanan_bersih:
        return False, "Gagal Tambah: Nama Layanan tidak boleh kosong."
    deskripsi_bersih: str = deskripsi.strip()
    if not deskripsi_bersih:
        return False, "Gagal Tambah: Deskripsi tidak boleh kosong."
    if harga_dasar < 0:
        return False, "Gagal Tambah: Harga Dasar tidak boleh negatif."
    satuan_bersih: str = satuan.strip()
    if not satuan_bersih:
        return False, "Gagal Tambah: Satuan tidak boleh kosong."
    for info in daftar_layanan.values():
        if str(info["nama_layanan"]).lower() == nama_layanan_bersih.lower():
            return False, f"Gagal Tambah: Layanan {nama_layanan_bersih} sudah terdaftar."

    id_baru: int = 1 if not daftar_layanan else max(daftar_layanan.keys()) + 1
    daftar_layanan[id_baru] = {
        "id_kategori": id_kategori,
        "nama_layanan": nama_layanan_bersih,
        "deskripsi": deskripsi_bersih,
        "harga_dasar": harga_dasar,
        "satuan": satuan_bersih,
        "recommended": recommended,
        "best_seller": best_seller,
        "express": express,
        "active": active
    }
    simpan_data(daftar_layanan)
    return True, f"Layanan berhasil ditambahkan dengan ID {id_baru}."


def ubah_data(id_data: int, id_kategori_baru: int, nama_layanan_baru: str, deskripsi_baru: str, harga_dasar_baru: int, satuan_baru: str, recommended_baru: bool, best_seller_baru: bool, express_baru: bool, active_baru: bool) -> tuple[bool, str]:
    if id_data not in daftar_layanan:
        return False, f"Gagal Ubah: Layanan dengan ID {id_data} tidak ditemukan."
    if id_kategori_baru not in kategori_core.ambil_semua_data():
        return False, f"Gagal Ubah: ID Kategori ({id_kategori_baru}) tidak ditemukan."
    nama_layanan_bersih: str = nama_layanan_baru.strip()
    if not nama_layanan_bersih:
        return False, "Gagal Ubah: Nama Layanan tidak boleh kosong."
    deskripsi_bersih: str = deskripsi_baru.strip()
    if not deskripsi_bersih:
        return False, "Gagal Ubah: Deskripsi tidak boleh kosong."
    if harga_dasar_baru < 0:
        return False, "Gagal Ubah: Harga Dasar tidak boleh negatif."
    satuan_bersih: str = satuan_baru.strip()
    if not satuan_bersih:
        return False, "Gagal Ubah: Satuan tidak boleh kosong."
    for id_item, info in daftar_layanan.items():
        if id_item != id_data and str(info["nama_layanan"]).lower() == nama_layanan_bersih.lower():
            return False, f"Gagal Ubah: {nama_layanan_bersih} sudah digunakan oleh ID {id_item}."

    daftar_layanan[id_data]["id_kategori"] = id_kategori_baru
    daftar_layanan[id_data]["nama_layanan"] = nama_layanan_bersih
    daftar_layanan[id_data]["deskripsi"] = deskripsi_bersih
    daftar_layanan[id_data]["harga_dasar"] = harga_dasar_baru
    daftar_layanan[id_data]["satuan"] = satuan_bersih
    daftar_layanan[id_data]["recommended"] = recommended_baru
    daftar_layanan[id_data]["best_seller"] = best_seller_baru
    daftar_layanan[id_data]["express"] = express_baru
    daftar_layanan[id_data]["active"] = active_baru
    simpan_data(daftar_layanan)
    return True, f"Layanan dengan ID {id_data} berhasil diperbarui."


def hapus_data(id_data: int) -> tuple[bool, str]:
    if id_data not in daftar_layanan:
        return False, f"Gagal Hapus: Layanan dengan ID {id_data} tidak ditemukan."
    del daftar_layanan[id_data]
    simpan_data(daftar_layanan)
    return True, f"Layanan ID {id_data} berhasil dihapus."