# Sintaks dan jebakan per database

Sintaks situs bisa berubah; cek bantuan pencarian di situsnya kalau hasilnya aneh.

| Database | Tempat | Sintaks | Jebakan |
|---|---|---|---|
| IEEE Xplore | Advanced Search → Command Search | `("penetration test*" OR pentest*) AND ("large language model*" OR LLM)`; tanda bintang boleh | Batas jumlah kata/wildcard per string; filter tahun dan jenis (Conferences/Journals) di panel kiri |
| ScienceDirect | Advanced search → Terms | Tanpa tanda bintang; maksimal sekitar 8 operator Boolean per kolom | String panjang ditolak; pecah jadi beberapa string |
| ACM Digital Library | Advanced Search | Mirip IEEE, tanda bintang boleh | Memblokir unduhan otomatis (Cloudflare); pengguna yang mengunduh. Hasil "The ACM Guide" lebih luas dari "ACM Full-Text" |
| Scopus | Advanced document search | `TITLE-ABS-KEY( … ) AND PUBYEAR > 2022 AND ( LIMIT-TO ( DOCTYPE , "ar" ) OR LIMIT-TO ( DOCTYPE , "cp" ) )` | Butuh login kampus |
| Google Scholar | Pencarian biasa | Tanpa tanda bintang, kutip untuk frasa | CAPTCHA, hasil tidak bisa diulang persis; pakai hanya sebagai pelengkap, catat jumlah halaman yang dibaca |
| Garuda / SINTA | garuda.kemdikbud.go.id, sinta.kemdikbud.go.id | Kata kunci bahasa Indonesia, Boolean terbatas | Bagus untuk konteks lokal; cek peringkat SINTA jurnalnya |
| arXiv | arxiv.org/search/advanced | Kata kunci + kategori (cs.CR, cs.AI) | *Preprint*; wajib diberi label dan cek versi terbit |
| OpenAlex / Semantic Scholar | API atau situs | Kata kunci | Bagus untuk verifikasi metadata dan mencari sitasi; batas pemakaian harian |

## Tips menyusun string

- Satu konsep = satu kurung berisi sinonim dengan `OR`.
- Mulai dari string yang longgar, catat jumlahnya, lalu persempit. Catat **semua** versi yang dijalankan (S1a, S1, S1b), bukan cuma yang terakhir.
- Kalau hasil ribuan, tambah konsep ketiga atau batasi ke judul/abstrak. Kalau hasil < 10, longgarkan sinonim.
- Simpan string persis yang diketik ke situs, termasuk filter yang dipakai.
