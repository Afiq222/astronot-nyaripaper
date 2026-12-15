"""Bikin berkas Excel log pencarian literatur.

Pakai (butuh openpyxl: pip install openpyxl):
  python buat_log.py Pencarian_Literatur.xlsx --topik "Judul atau topik TA"
Berkas yang sudah ada tidak ditimpa kecuali pakai --timpa.
"""
import argparse, datetime, pathlib, sys

SHEETS = {
    'Search string': ['Kode', 'Fokus', 'Dipakai untuk (bab)', 'IEEE Xplore', 'ScienceDirect',
                      'ACM DL', 'Scopus', 'Google Scholar', 'Garuda/SINTA'],
    'Log pencarian': ['Tanggal', 'Database', 'Kode', 'Search string persis', 'Filter',
                      'Hasil tanpa filter', 'Hasil setelah filter', 'Judul dibaca',
                      'Lolos saring judul', 'Abstrak dibaca', 'Lolos saring abstrak',
                      'Teks lengkap dibaca', 'Dipakai', 'Status'],
    'Kriteria seleksi': ['Jenis (Masuk/Keluar)', 'Kriteria'],
    'Saring': ['Kode hasil', 'Database', 'Kode string', 'Urutan', 'Judul', 'Tahun', 'Terbit di',
               'DOI', 'Lolos judul?', 'Lolos abstrak?', 'Teks lengkap?', 'Keputusan', 'Alasan'],
    'Hasil terpilih': ['No', 'ID', 'Kode hasil', 'Menguatkan apa', 'Prioritas', 'Topik',
                       'Kegunaan (dari bacaan)', 'Referensi lengkap', 'Tahun', 'Akses', 'Catatan'],
}
CARA = [
    'LOG PENCARIAN LITERATUR',
    '1. Isi sheet "Search string": satu baris per kode string (S1, S2, ...), satu kolom per database.',
    '2. Setiap kali menjalankan string, tambah satu baris di "Log pencarian" (tanggal, string persis, filter, jumlah).',
    '3. Tetapkan "Kriteria seleksi" SEBELUM menyaring.',
    '4. Catat setiap hasil yang disaring di "Saring" dengan keputusan dan alasan. Duplikat ditandai, tidak dihapus.',
    '5. Yang dipakai di naskah masuk "Hasil terpilih".',
    '6. Jalankan ringkas_log.py untuk tabel alur penyaringan.',
]


def buat(path, topik):
    from openpyxl import Workbook
    from openpyxl.styles import Font
    wb = Workbook()
    ws = wb.active
    ws.title = 'Cara pakai'
    ws.append([CARA[0]])
    ws.append([f'Topik: {topik}. Dibuat {datetime.date.today():%d %b %Y}.'])
    for baris in CARA[1:]:
        ws.append([baris])
    ws['A1'].font = Font(bold=True, size=14)
    ws.column_dimensions['A'].width = 110
    for nama, kolom in SHEETS.items():
        s = wb.create_sheet(nama)
        s.append(kolom)
        for c in s[1]:
            c.font = Font(bold=True)
        s.freeze_panes = 'A2'
        for i in range(1, len(kolom) + 1):
            s.column_dimensions[s.cell(1, i).column_letter].width = 18
    wb.save(path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('xlsx')
    ap.add_argument('--topik', default='(isi topik)')
    ap.add_argument('--timpa', action='store_true')
    a = ap.parse_args()
    p = pathlib.Path(a.xlsx)
    if p.exists() and not a.timpa:
        sys.exit(f'{p} sudah ada; pakai --timpa kalau memang mau diganti.')
    buat(p, a.topik)
    print('dibuat', p)


if __name__ == '__main__':
    if len(sys.argv) == 1:  # uji diri
        import tempfile, openpyxl
        f = pathlib.Path(tempfile.mkdtemp()) / 'uji.xlsx'
        buat(f, 'uji')
        wb = openpyxl.load_workbook(f)
        assert wb.sheetnames == ['Cara pakai'] + list(SHEETS)
        assert wb['Log pencarian'].cell(1, 6).value == 'Hasil tanpa filter'
        print('uji diri ok')
    else:
        main()
