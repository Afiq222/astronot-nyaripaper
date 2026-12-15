# astronot-nyaripaper 🚀🔭

Skill [Claude Code](https://docs.claude.com/en/docs/claude-code) buat **nyari dan nyatet pencarian literatur secara sistematis**, biar tinjauan pustakamu punya jejak yang bisa dipertanggungjawabkan: string apa, di database mana, tanggal berapa, dapet berapa, kenapa dibuang, kenapa dipakai.

## Buat apa?

- Penguji nanya "nyarinya di mana aja? Dapet berapa?" dan kamu mau jawab pakai angka.
- Kampus minta lampiran metode pencarian atau alur ala PRISMA.
- Mau nulis "belum ada penelitian tentang X" tanpa kena semprot karena klaimnya kebesaran.
- Bingung nyusun *search string* yang beda-beda aturannya di IEEE, ScienceDirect, ACM, Scopus.

## Cara kerjanya

```
 topik & rumusan masalah
        │
        ▼
 kode string S1, S2, ... ──▶ kata kunci + sinonim ──▶ string per database
        │
        ▼
 kriteria masuk/keluar (ditetapkan SEBELUM nyari)
        │
        ▼
 log Excel: tanggal │ database │ string persis │ jumlah hasil
        │
        ▼
 saring judul ──▶ saring abstrak ──▶ baca lengkap ──▶ dipakai
        │
        ▼
 tabel alur + paragraf metode pencarian buat Bab 2/lampiran
```

1. **Pahami topiknya.** Tiap hal yang mau dibuktikan lewat pustaka jadi satu kode string (S1 = "metode X untuk Y", S2 = "pembanding terdekat", dst.).
2. **Susun string.** Sinonim digabung `OR`, antarkonsep `AND`, lalu disesuaikan sama aturan tiap database (ada contekannya di `references/sintaks_database.md`).
3. **Kriteria dulu, baru nyari**, biar nggak milih-milih setelah lihat hasil.
4. **Bikin log Excel**: `python scripts/buat_log.py Pencarian_Literatur.xlsx --topik "judul TA"`. Isinya sheet *Search string, Log pencarian, Kriteria seleksi, Saring, Hasil terpilih*.
5. **Kamu yang jalanin pencarian** di situs database (banyak yang butuh login kampus). Claude bantu baca hasil ekspor (CSV/RIS/BibTeX) dan ngisi log.
6. **Saring bertahap**, tiap keputusan dicatat dengan alasan satu kalimat. Duplikat antar-database ditandai, bukan dihapus.
7. **Ringkas**: `python scripts/ringkas_log.py Pencarian_Literatur.xlsx` → tabel jumlah per tahap per database, siap ditempel ke lampiran.
8. **Paragraf metode pencarian** buat Bab 2, yang kamu tulis ulang pakai gayamu.

## Contoh ngobrol

- "Bikinin search string buat topik deteksi phishing pakai machine learning, untuk IEEE dan ScienceDirect."
- "Ini hasil ekspor CSV dari Scopus, bantu saring judulnya sesuai kriteriaku."
- "Ringkas log pencarianku jadi tabel buat lampiran."

## Isi repo

| Berkas | Isi |
|---|---|
| `SKILL.md` | Alur dan aturan pencarian |
| `references/sintaks_database.md` | Sintaks dan jebakan 8 database (termasuk Garuda dan SINTA) |
| `references/kriteria_dan_alur.md` | Templat kriteria inklusi/eksklusi, tahap saring, contoh paragraf metode |
| `scripts/buat_log.py` | Bikin berkas Excel log pencarian |
| `scripts/ringkas_log.py` | Hitung alur penyaringan jadi tabel Markdown |

## Pasang

```
git clone https://github.com/Afiq222/astronot-nyaripaper "$HOME/.claude/skills/astronot-nyaripaper"
pip install openpyxl
```

Uji skrip: `python scripts/buat_log.py` dan `python scripts/ringkas_log.py` tanpa argumen.

## Batasan

- Claude nggak nembus CAPTCHA atau blokir situs (Google Scholar, ACM, dll.); bagian itu kamu yang jalanin.
- Jumlah hasil database berubah tiap hari, makanya tanggal pencarian wajib dicatat.
- Claude nggak ngarang paper atau DOI. Yang belum dicek ditulis "belum dicek".

---

## 🚀 Seri astronot

| Skill | Buat apa |
|---|---|
| [astronot-nulis](https://github.com/Afiq222/astronot-nulis) | Nulis dan revisi naskah per versi, ditelaah dua "penelaah" |
| [astronot-cekkutipan](https://github.com/Afiq222/astronot-cekkutipan) | Cek kutipan terhadap PDF sumber, stabilo buktinya |
| [astronot-nyaripaper](https://github.com/Afiq222/astronot-nyaripaper) | Nyari dan nyatet pencarian literatur secara sistematis |
| [astronot-latiansidang](https://github.com/Afiq222/astronot-latiansidang) | Latian sidang bareng Claude sebagai dosen penguji |
| [astronot-beresinfolder](https://github.com/Afiq222/astronot-beresinfolder) | Beresin folder TA tanpa ngehapus apa pun |

## Lisensi

MIT. Bebas dipakai, diubah, dan dibagikan; lihat berkas `LICENSE`.
