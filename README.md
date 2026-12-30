# IM PMI: Template Kerja Tim

Template repo untuk tim Information Management (IM) PMI saat latihan atau operasi respons bencana. Isinya formulir tugas, papan Kanban dengan progress otomatis, struktur folder, dan panduan singkat.

| Aplikasi | Dipakai untuk |
|---|---|
| **GitHub** | Membagi tugas, melacak progress, mencatat keputusan |
| **SharePoint** | Menyimpan dokumen dan data kerja |
| **Microsoft Teams** | Komunikasi dan koordinasi |

> [!WARNING]
> Jangan simpan data pribadi penyintas atau relawan di repo ini. Simpan di SharePoint, lalu tempel tautannya.

## Progress Tim

<!-- PROJECT_PROGRESS:START -->
![Progress](https://geps.dev/progress/0)

**Progress Kanban:** 0/0 item selesai (0%).
<!-- PROJECT_PROGRESS:END -->

Angka ini diperbarui setiap jam dari GitHub Project setelah [disetel](docs/CARA_PAKAI_PROGRESS.md).

## Mulai Pakai

1. Klik **Use this template → Create a new repository** di halaman repo ini.
2. Di repo barumu, ganti tautan `#` pada tabel [Saluran Komunikasi](#saluran-komunikasi).
3. Buat papan Kanban dan setel progress otomatis dengan [panduan ini](docs/CARA_PAKAI_PROGRESS.md).
4. Pasang [label issue](docs/LABEL_ISSUE.md). Label tidak ikut tersalin dari template.
5. Buat tugas pertama lewat **Issues → New issue → Tasking 8-Field**.

## Saluran Komunikasi

| Kanal | Fungsi | Tautan |
|---|---|---|
| Teams | Diskusi formal dan koordinasi | [Buka Teams](#) |
| SharePoint | Penyimpanan dokumen kerja | [Buka SharePoint](#) |
| GitHub Project | Papan Kanban tim | [Buka Project](#) |
| WhatsApp | Koordinasi cepat | [Buka WhatsApp](#) |

## Alur Tugas

Satu tugas = satu issue = satu kartu di papan Kanban.

```text
To Do → In Progress → Review → Done
```

Setiap issue memakai format 8-field, dan semua kolomnya wajib diisi:

| Field | Isi |
|---|---|
| Apa | Tugas yang harus dikerjakan |
| Tujuan | Alasan tugas diperlukan |
| Hasil | Output akhir yang diharapkan |
| Format | Bentuk output: Excel, PDF, Markdown, Peta, Dashboard, Slide |
| Prioritas | Tinggi, Sedang, atau Rendah |
| Deadline | Tanggal dan jam batas pengerjaan |
| Sumber Data / Referensi | Dataset, dokumen, atau tautan |
| Requester | Pihak yang meminta tugas |

## Struktur Folder

```text
├── 00_Admin/            Jadwal, notulen, catatan keputusan
├── D_Data/
│   ├── 1_Sekunder/      Data dari pihak lain
│   ├── 2_Prime/         Data yang dikumpulkan tim sendiri
│   ├── 3_Analisis/      Data bersih dan hasil olahan
│   ├── 4_Kobo/          XLSForm dan ekspor KoboToolbox
│   └── Image/           Foto dan gambar pendukung
├── P_Produk/
│   ├── P1_Laporan/      SitRep, 4W, slide
│   ├── P2_Peta/         Peta dan proyek QGIS
│   └── P3_Dashboard/    File dashboard
└── Z_Arsip/             Versi lama
```

Aturan pakai dan format nama file ada di [panduan struktur folder](docs/STRUKTUR_FOLDER.md).

## Panduan

- [Cara pakai progress otomatis](docs/CARA_PAKAI_PROGRESS.md)
- [Struktur folder dan nama file](docs/STRUKTUR_FOLDER.md)
- [Label issue](docs/LABEL_ISSUE.md)
- [E-learning IM Cell PMI](https://indrautomoputra.github.io/elearning-im/): materi belajar untuk relawan baru
