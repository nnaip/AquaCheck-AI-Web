"""Siapkan folder publik AquaCheck AI dari aset lokal, tanpa pelatihan ulang."""
from pathlib import Path
import argparse
import csv
import json
import shutil

ROOT = Path(__file__).resolve().parent
FEATURES = ['ph', 'Hardness', 'Solids', 'Chloramines', 'Sulfate', 'Conductivity',
            'Organic_carbon', 'Trihalomethanes', 'Turbidity']


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dataset', type=Path, default=ROOT / 'data/water_potability.csv',
                        help='Lokasi dataset asli jika belum tersedia di data/.')
    args = parser.parse_args()
    dataset = args.dataset.resolve()
    # Gunakan salinan dari hasil build lama jika folder data belum tersedia.
    if not dataset.is_file() and args.dataset == ROOT / 'data/water_potability.csv':
        dataset = ROOT / 'dist/data/water_potability.csv'
    if not dataset.is_file():
        raise SystemExit('Dataset asli belum ada. Salin ke data/water_potability.csv atau gunakan --dataset.')
    with dataset.open(encoding='utf-8-sig', newline='') as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != FEATURES + ['Potability']:
            raise SystemExit('Kolom dataset tidak sesuai.')
        rows = list(reader)
    if len(rows) != 3276 or sum(r['Potability'] == '0' for r in rows) != 1998 or sum(r['Potability'] == '1' for r in rows) != 1278:
        raise SystemExit('Jumlah sampel atau distribusi kelas tidak sesuai proyek.')
    for name in ('aquacheck_model.onnx', 'conversion_validation.json'):
        if not (ROOT / 'models' / name).is_file():
            raise SystemExit(f'File konversi belum ada: models/{name}')
    v = json.loads((ROOT / 'models/conversion_validation.json').read_text(encoding='utf-8'))
    if (v['features'] != FEATURES or v['classes'] != [0, 1] or v['label_mismatches'] != 0
            or not 0 <= v['max_probability_difference'] <= 0.0001
            or v['test_samples'] != 819 or v['demo_samples'] != 2):
        raise SystemExit('Laporan validasi konversi tidak sesuai.')
    canonical = ROOT / 'data/water_potability.csv'
    canonical.parent.mkdir(exist_ok=True)
    if dataset.resolve() != canonical.resolve():
        shutil.copy2(dataset, canonical)
    files = ['index.html', 'assets/style.css', 'assets/app.js', 'assets/favicon.svg',
             'models/evaluation.json', 'models/cv_results.csv', 'models/aquacheck_model.onnx',
             'models/conversion_validation.json', 'data/water_potability.csv', '_headers']
    files += [f'evaluation/{name}' for name in ('hasil_pengulangan.csv', 'ringkasan_skenario.csv',
              'penelusuran_pohon.csv', 'probabilitas_pohon.csv', 'konfigurasi_pengujian.json')]
    for name in files:
        if not (ROOT / name).is_file():
            raise SystemExit(f'Aset tidak tersedia: {name}')
    # Hanya aset dalam daftar di atas yang diterbitkan, bukan .venv atau notebook.
    dist = ROOT / 'dist'
    dist.mkdir(exist_ok=True)
    for name in files:
        dest = dist / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / name, dest)
    print('BERHASIL: folder dist siap. Lakukan pengujian browser sebelum publikasi.')


if __name__ == '__main__':
    main()
