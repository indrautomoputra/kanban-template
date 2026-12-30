# 🟥 IM PMI — Template Kerja Tim

Repo ini digunakan oleh tim Information Management (IM) untuk mengelola tasking, progres kerja, output, dan dokumentasi keputusan selama latihan atau operasi respons bencana.

Repo ini dapat dipakai bersama **Microsoft Teams**, **SharePoint**, dan **GitHub Project Kanban**. Teams digunakan untuk komunikasi dan koordinasi. SharePoint digunakan untuk penyimpanan dokumen kerja. GitHub digunakan untuk tasking, pelacakan progres, dan dokumentasi kerja.

---

## 🚀 Mulai Pakai

1. Salin repo ini, lalu ganti tautan `#` di tabel Saluran Komunikasi.
2. Buat papan Kanban dan setel progress otomatis: [panduan](docs/CARA_PAKAI_PROGRESS.md).
3. Pasang label: [daftar label](docs/LABEL_ISSUE.md).
4. Buat tugas pertama lewat **Issues → New issue**.

> ⚠️ Jangan simpan data pribadi penyintas atau relawan di repo ini. Simpan di SharePoint, lalu tempel tautannya.

---

## 📈 Progress Project Kanban

<!-- PROJECT_PROGRESS:START -->
![Progress](https://geps.dev/progress/0)

**Progress Kanban:** 0/0 item selesai (0%).
<!-- PROJECT_PROGRESS:END -->

> Progress dihitung otomatis dari GitHub Project Kanban berdasarkan jumlah item berstatus `Done` dibandingkan total item yang memiliki field `Status`.

---

## 📞 Saluran Komunikasi Tim

| Kanal | Fungsi | Tautan |
|---|---|---|
| 💬 Teams | Diskusi formal dan koordinasi | [Buka Teams](#) |
| 📂 SharePoint | Penyimpanan dokumen kerja | [Buka SharePoint](#) |
| 🗂️ GitHub Project Kanban | Tasking dan tracking progres | [Buka Project](#) |
| 📱 WhatsApp | Koordinasi cepat | [Buka WA](#) |

---

## 📁 Struktur Folder Kerja

```text
├── 00_Admin/
├── D_Data/
│   ├── 1_Sekunder/
│   ├── 2_Prime/
│   ├── 3_Analisis/
│   ├── 4_Kobo/
│   └── Image/
├── P_Produk/
│   ├── P1_Laporan/
│   ├── P2_Peta/
│   └── P3_Dashboard/
└── Z_Arsip/
```

---

## 🧩 Format Tasking 8-Field

Setiap issue harus memakai format 8-field. Buka **Issues → New issue → Tasking 8-Field**, formulirnya sudah siap diisi:

| Field | Isi |
|---|---|
| Apa | Tugas yang harus dikerjakan |
| Tujuan | Alasan tugas diperlukan |
| Hasil | Output akhir yang diharapkan |
| Format | Bentuk output (Excel, PDF, Markdown, Peta, Dashboard, Slide) |
| Prioritas | Tinggi / Sedang / Rendah |
| Deadline | Tanggal dan jam batas pengerjaan |
| Sumber Data / Referensi | Dataset, dokumen, tautan |
| Requester | Pihak yang meminta tugas |

---

## ⚙️ Integrasi Progress Otomatis

Blok progress di atas diperbarui setiap jam oleh workflow GitHub Actions, setelah disetel sesuai [panduan ini](docs/CARA_PAKAI_PROGRESS.md).

Workflow menghitung:

```text
Progress = jumlah item Done ÷ total item dengan Status × 100
```

Status yang dihitung selesai: `Done`, `Selesai`, `Completed`, `Complete`.

---

## 📎 Dokumen Pendukung

- [Cara pakai progress](docs/CARA_PAKAI_PROGRESS.md): menyetel papan Kanban dan progress otomatis
- [Struktur folder](docs/STRUKTUR_FOLDER.md): isi tiap folder dan aturan nama file
- [Label issue](docs/LABEL_ISSUE.md): label yang disarankan
- [Template issue 8-field](.github/ISSUE_TEMPLATE/tasking-8-field.yml): formulir tasking
- [E-learning IM Cell PMI](https://indrautomoputra.github.io/elearning-im/): materi belajar untuk relawan baru
