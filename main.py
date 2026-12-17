"""Burung hantu barista yang mengantuk.

Skrip ini menyalin entry.png di sampingnya ke direktori keluaran
dari MAKEFUN_OUTPUT_DIR, atau /output sebagai bawaan.
"""

import os
import shutil
from pathlib import Path


def salin_gambar() -> Path:
    asal = Path(__file__).resolve().parent / "entry.png"
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    tujuan = folder / "entry.png"
    shutil.copyfile(asal, tujuan)
    assert tujuan.stat().st_size == asal.stat().st_size > 0
    return tujuan


if __name__ == "__main__":
    salin_gambar()
