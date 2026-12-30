# Label GitHub Issue

Status tugas dilihat dari kolom Kanban, jadi tidak perlu label status. Pakai satu label prioritas dan satu label jenis per issue.

| Label | Warna | Dipakai untuk |
|---|---|---|
| `tugas` | `#1D76DB` | Semua tasking (dipasang otomatis oleh template issue) |
| `prioritas: tinggi` | `#B60205` | Harus selesai hari ini |
| `prioritas: sedang` | `#FBCA04` | Selesai sesuai deadline |
| `prioritas: rendah` | `#0E8A16` | Dikerjakan setelah yang lain |
| `jenis: data` | `#5319E7` | Pengumpulan, pembersihan, analisis |
| `jenis: laporan` | `#0052CC` | SitRep, 4W, slide |
| `jenis: peta` | `#006B75` | Peta dan data spasial |
| `jenis: dashboard` | `#D93F0B` | Dashboard |
| `terhambat` | `#000000` | Tidak bisa lanjut. Tulis alasannya di komentar |

## Memasang label

Label tidak ikut tersalin saat repo dibuat dari template. Buat lewat **Issues → Labels → New label**, atau jalankan perintah ini di folder repo ([GitHub CLI](https://cli.github.com/)):

```bash
gh label create "tugas" --color 1D76DB
gh label create "prioritas: tinggi" --color B60205
gh label create "prioritas: sedang" --color FBCA04
gh label create "prioritas: rendah" --color 0E8A16
gh label create "jenis: data" --color 5319E7
gh label create "jenis: laporan" --color 0052CC
gh label create "jenis: peta" --color 006B75
gh label create "jenis: dashboard" --color D93F0B
gh label create "terhambat" --color 000000
```
