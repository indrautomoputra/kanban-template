# Struktur Folder Kerja

Pakai susunan yang sama di SharePoint dan di repo ini. Dokumen kerja disimpan di **SharePoint**; repo hanya untuk file yang aman dibagikan.

> **Jangan simpan data pribadi penyintas atau relawan di repo ini**, apalagi kalau repo-nya publik. File yang sudah ter-commit tetap ada di riwayat walaupun dihapus.

| Folder | Isi |
|---|---|
| `00_Admin/` | Daftar tim, jadwal, notulen, catatan keputusan |
| `D_Data/1_Sekunder/` | Data dari pihak lain: BPBD, BPS, BMKG, batas wilayah |
| `D_Data/2_Prime/` | Data yang dikumpulkan tim sendiri di lapangan |
| `D_Data/3_Analisis/` | Data yang sudah dibersihkan dan hasil olahannya |
| `D_Data/4_Kobo/` | XLSForm dan ekspor KoboToolbox |
| `D_Data/Image/` | Foto dan gambar pendukung |
| `P_Produk/P1_Laporan/` | SitRep, 4W, slide |
| `P_Produk/P2_Peta/` | Peta jadi dan file proyek QGIS |
| `P_Produk/P3_Dashboard/` | File dashboard |
| `Z_Arsip/` | Versi lama yang tidak dipakai lagi |

## Aturan pakai

1. Jangan mengedit data mentah di `1_Sekunder`, `2_Prime`, dan `4_Kobo`. Salin dulu ke `3_Analisis`.
2. Nama file: `YYYY-MM-DD_Tipe_Deskripsi_v{N}.ext`, contoh `2026-06-17_SitRep_Harian_v1.docx`.
3. Pindahkan versi lama ke `Z_Arsip`, jangan dihapus.

## Padanan dengan e-learning IM

[Topik 02 e-learning](https://indrautomoputra.github.io/elearning-im/topics/02-setup-orientasi-sistem.html) memakai nama folder yang lebih sederhana:

| E-learning | Di sini |
|---|---|
| `01_Data/Incoming` | `D_Data/1_Sekunder`, `2_Prime`, `4_Kobo` |
| `01_Data/Cleaned` | `D_Data/3_Analisis` |
| `01_Data/Archive` | `Z_Arsip` |
| `02_Analysis/SitRep` | `P_Produk/P1_Laporan` |
