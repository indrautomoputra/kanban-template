"""Jalankan: python scripts/test_update_project_progress.py"""
from update_project_progress import README, render, update

assert "0/0 item selesai (0%)" in render([])
assert "2/3 item selesai (66%)" in render(["Done", " selesai ", "In Progress"])
assert "199/200 item selesai (99%)" in render(["Done"] * 199 + ["Review"])  # 100% hanya kalau semua selesai

old = "atas\n" + render([]) + "\nbawah"
new = update(old, ["Done"])
assert new.startswith("atas\n") and new.endswith("\nbawah")
assert "1/1 item selesai (100%)" in new and "0/0" not in new
assert update(new, ["Done"]) == new

try:
    update("tanpa penanda", [])
except SystemExit:
    pass
else:
    raise AssertionError("README tanpa penanda harus gagal")

assert "1/1" in update(README.read_text(encoding="utf-8"), ["Done"])
print("OK")
