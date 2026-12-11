import os


def bersihkan_layar() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def input_angka(pesan: str) -> int:
    while True:
        try:
            return int(input(pesan))
        except ValueError:
            print("Input tidak valid! Harap masukkan angka bulat.")


def input_desimal(pesan: str) -> float:
    while True:
        try:
            return float(input(pesan))
        except ValueError:
            print("Input tidak valid! Harap masukkan angka (boleh desimal).")


def input_ya_tidak(pesan: str) -> bool:
    while True:
        jawaban: str = input(pesan).strip().lower()
        if jawaban == "y":
            return True
        elif jawaban == "n":
            return False
        else:
            print("Input tidak valid! Harap ketik 'y' untuk Ya atau 'n' untuk Tidak.")