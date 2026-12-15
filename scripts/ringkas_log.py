"""Ringkas sheet "Log pencarian" jadi tabel alur penyaringan per database (Markdown).

Pakai (butuh openpyxl):
  python ringkas_log.py Pencarian_Literatur.xlsx
Sel kosong atau bukan angka dihitung 0 dan ditandai "(ada sel kosong)".
"""
import sys

TAHAP = ['Hasil tanpa filter', 'Hasil setelah filter', 'Lolos saring judul',
         'Lolos saring abstrak', 'Teks lengkap dibaca', 'Dipakai']


def ringkas(baris_log):
    """baris_log: list of dict. Kembalikan (total per db per tahap, set db yang ada sel kosong)."""
    total, kosong = {}, set()
    for b in baris_log:
        db = b.get('Database') or '(tanpa nama)'
        t = total.setdefault(db, {k: 0 for k in TAHAP})
        for k in TAHAP:
            v = b.get(k)
            if isinstance(v, (int, float)):
                t[k] += int(v)
            else:
                kosong.add(db)
    return total, kosong


def tabel(total, kosong):
    dbs = list(total)
    out = ['| Tahap | ' + ' | '.join(dbs) + ' | Total |', '|' + '---|' * (len(dbs) + 2)]
    for k in TAHAP:
        nilai = [total[d][k] for d in dbs]
        out.append(f'| {k} | ' + ' | '.join(map(str, nilai)) + f' | {sum(nilai)} |')
    if kosong:
        out.append('')
        out.append('Ada sel kosong/bukan angka di: ' + ', '.join(sorted(kosong)) + ' (dihitung 0, cek lagi).')
    return '\n'.join(out)


def main(path):
    import openpyxl
    ws = openpyxl.load_workbook(path, data_only=True)['Log pencarian']
    rows = list(ws.iter_rows(values_only=True))
    kepala = list(rows[0])
    data = [dict(zip(kepala, r)) for r in rows[1:] if any(r)]
    print(tabel(*ringkas(data)))


if __name__ == '__main__':
    if len(sys.argv) == 1:  # uji diri
        t, k = ringkas([{'Database': 'IEEE', 'Hasil tanpa filter': 10, 'Dipakai': 2},
                        {'Database': 'IEEE', 'Hasil tanpa filter': 5, 'Dipakai': 1}])
        assert t['IEEE']['Hasil tanpa filter'] == 15 and t['IEEE']['Dipakai'] == 3
        assert 'IEEE' in k  # tahap lain kosong
        assert '| Total |' in tabel(t, k)
        print('uji diri ok')
    else:
        main(sys.argv[1])
