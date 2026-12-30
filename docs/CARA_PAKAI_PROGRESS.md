# Cara Pakai Progress Otomatis

Angka progress di README dihitung dari GitHub Project setiap jam oleh workflow **Perbarui Progress Kanban**. Selama belum disetel, workflow ini dilewati dan README tetap menampilkan 0/0.

## Setel sekali di awal

1. **Buat papan Kanban.** Di profil atau organisasi GitHub: **Projects → New project → Board**. Atur pilihan field `Status` menjadi `To Do`, `In Progress`, `Review`, `Done`.
2. **Catat nomor project** dari alamatnya. Contoh: `github.com/users/nama/projects/3` berarti nomornya `3`.
3. **Buat token.** Buka **Settings akun → Developer settings → Personal access tokens → Tokens (classic)**, lalu centang `read:project` saja. Token bawaan GitHub Actions tidak bisa membaca Project.
4. **Isi setelan repo** di **Settings → Secrets and variables → Actions**:

   | Tab | Nama | Isi |
   |---|---|---|
   | Secrets | `PROJECT_TOKEN` | Token dari langkah 3 |
   | Variables | `PROJECT_NUMBER` | Nomor project |
   | Variables | `PROJECT_OWNER` | Pemilik project. Isi hanya kalau berbeda dari pemilik repo |

5. **Coba jalankan.** Buka **Actions → Perbarui Progress Kanban → Run workflow**.

Supaya issue baru otomatis masuk papan, buka project lalu aktifkan **Workflows → Auto-add to project**.

## Cara menghitung

```text
Progress = jumlah item selesai ÷ total item dengan Status × 100
```

- Dihitung selesai: `Done`, `Selesai`, `Completed`, `Complete`.
- Item tanpa `Status` tidak dihitung.
- Item yang diarsipkan tetap dihitung.
- Persentase dibulatkan ke bawah, jadi 100% hanya muncul kalau semua item selesai.

## Kalau tidak jalan

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| Workflow berstatus *Skipped* | `PROJECT_NUMBER` belum diisi | Isi di tab **Variables**, bukan Secrets |
| Gagal di "Hitung progress" | Token salah, kedaluwarsa, atau nomor/pemilik project keliru | Cek langkah 2 sampai 4 |
| Gagal di "Simpan README" | Branch utama diproteksi | Izinkan GitHub Actions melakukan push |
| Penanda tidak ditemukan | Baris `PROJECT_PROGRESS` di README terhapus | Kembalikan kedua baris penandanya |
| Berhenti sendiri | GitHub mematikan jadwal di repo publik yang 60 hari tanpa aktivitas | Aktifkan lagi di tab **Actions** |
