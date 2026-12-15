---
name: astronot-nyaripaper
description: Nyari dan nyatet pencarian literatur secara sistematis buat skripsi/TA/tesis, biar bisa dipertanggungjawabkan di Bab 2 atau lampiran. Pakai kalau pengguna bilang "bantu nyari paper", "bikin search string", "log pencarian literatur", "SLR", "tinjauan pustaka sistematis", "kriteria inklusi eksklusi", "PRISMA", "berapa paper yang kutemukan", atau mau nyaring hasil pencarian dari IEEE, ScienceDirect, ACM, Scopus, Google Scholar, Garuda, atau SINTA.
---

# astronot-nyaripaper 🚀🔭

Biar tinjauan pustaka nggak cuma "nemu di Google", tapi ada jejaknya: string apa, di database mana, tanggal berapa, dapet berapa, kenapa dibuang, kenapa dipakai. Penguji sering nanya "nyarinya di mana aja?", dan skill ini bikin kamu bisa jawab pakai angka.

## Alurnya

1. **Pahami topiknya.** Minta judul, rumusan masalah, dan 2–3 hal yang mau dibuktikan lewat pustaka (misalnya "belum ada yang menggabungkan A dan B", "metode X dipakai untuk Y"). Tiap hal ini jadi satu **kode string** (S1, S2, …).
2. **Susun kata kunci** per konsep (konsep utama, sinonim, singkatan, istilah Inggris dan Indonesia). Gabung pakai `OR` di dalam konsep dan `AND` antarkonsep. Panduan sintaks per database ada di `references/sintaks_database.md`.
3. **Tetapkan kriteria** sebelum nyari (biar nggak milih-milih setelah lihat hasil): rentang tahun, jenis terbitan, bahasa, topik masuk dan keluar. Templat di `references/kriteria_dan_alur.md`.
4. **Bikin berkas log Excel** pakai `python scripts/buat_log.py Pencarian_Literatur.xlsx --topik "<judul>"`. Isinya sheet: Cara pakai, Search string, Log pencarian, Kriteria seleksi, Saring, Hasil terpilih, Ringkasan alur.
5. **Jalankan pencarian.** Pengguna yang menjalankan di situs database (banyak yang butuh login kampus atau memblokir akses otomatis). Claude bantu nyusun string, membaca hasil ekspor (CSV/RIS/BibTeX), dan ngisi log.
6. **Saring bertahap**: judul → abstrak → teks lengkap. Tiap keputusan dicatat dengan alasan satu kalimat. Duplikat antar-database ditandai, bukan dihapus.
7. **Ringkas alurnya** (jumlah tiap tahap, gaya PRISMA) pakai `python scripts/ringkas_log.py Pencarian_Literatur.xlsx`, hasilnya tabel Markdown buat lampiran.
8. **Tulis paragraf metode pencarian** untuk Bab 2/lampiran: database, tanggal, string (atau rujuk ke lampiran), kriteria, angka tiap tahap. Ingetin pengguna buat nulis ulang pakai gayanya sendiri.

## Aturan main

- **Jangan ngarang paper, DOI, angka hasil, atau isi abstrak.** Kalau belum dicek, tulis "belum dicek". Pakai alat verifikasi rujukan (OpenAlex/Crossref) kalau ada.
- **Jangan nembus CAPTCHA atau blokir situs.** Google Scholar, ACM, dan sebagian penerbit memblokir akses otomatis; minta pengguna nyari dan ngunduh sendiri.
- **Utamakan yang sudah terbit** (jurnal/prosiding ber-*review*). *Preprint* boleh kalau kampus ngizinin, tapi dicatat sebagai *preprint* dan dicek apakah ada versi terbitnya.
- **Catat tanggal pencarian.** Jumlah hasil database berubah tiap hari.
- **Klaim "belum ada penelitian tentang X"** cuma boleh ditulis sebatas yang dicari: "dari penelusuran di IEEE, ScienceDirect, dan ACM dengan string S1–S3 per <tanggal>, belum ditemukan …".
- Jangan kirim data pribadi pengguna ke layanan luar.

## Isi skill

- `references/sintaks_database.md`: sintaks dan jebakan tiap database.
- `references/kriteria_dan_alur.md`: templat kriteria inklusi/eksklusi dan alur penyaringan.
- `scripts/buat_log.py`: bikin berkas Excel log pencarian (butuh `openpyxl`).
- `scripts/ringkas_log.py`: hitung alur penyaringan dari berkas log jadi tabel Markdown.
