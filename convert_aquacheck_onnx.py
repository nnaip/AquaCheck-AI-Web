"""Ekspor pipeline AquaCheck AI yang sudah dilatih; tanpa training ulang."""
from pathlib import Path
import argparse
import json
import hashlib
import joblib
import numpy as np
import pandas as pd
import sklearn
import onnx
import onnxruntime as ort
from sklearn.model_selection import train_test_split
from skl2onnx import convert_sklearn
from skl2onnx.common.data_types import FloatTensorType

FEATURES = ['ph', 'Hardness', 'Solids', 'Chloramines', 'Sulfate',
            'Conductivity', 'Organic_carbon', 'Trihalomethanes', 'Turbidity']


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, required=True,
                        help='Folder aplikasi Streamlit lama (berisi models dan data).')
    args = parser.parse_args()
    source = args.source.resolve()
    model_path = source / 'models' / 'aquacheck_model.pkl'
    report_path = source / 'models' / 'evaluation.json'
    dataset_path = source / 'data' / 'water_potability.csv'
    for path in (model_path, report_path, dataset_path):
        if not path.is_file():
            raise FileNotFoundError(f'Berkas tidak ditemukan: {path}')
    report = json.loads(report_path.read_text(encoding='utf-8'))
    if sklearn.__version__ != report['sklearn_version']:
        raise RuntimeError(f"Gunakan scikit-learn {report['sklearn_version']}; saat ini {sklearn.__version__}.")
    original_sha = hashlib.sha256(model_path.read_bytes()).hexdigest()
    # Muat hanya model proyek asli yang dipercaya.
    model = joblib.load(model_path)
    classifier = model.named_steps['classifier']
    assert list(model.feature_names_in_) == FEATURES
    assert list(model.classes_) == [0, 1] and classifier.n_estimators == 200
    assert classifier.max_depth == 12 and classifier.min_samples_leaf == 5
    assert classifier.max_features == 0.7 and classifier.class_weight == 'balanced'
    # ColumnTransformer menggunakan nama kolom; sediakan satu tensor per fitur.
    graph = convert_sklearn(
        model, initial_types=[(name, FloatTensorType([None, 1])) for name in FEATURES],
        options={id(classifier): {'zipmap': False}},
        target_opset={'': 17, 'ai.onnx.ml': 3},
    )
    onnx.checker.check_model(graph)
    session = ort.InferenceSession(graph.SerializeToString(), providers=['CPUExecutionProvider'])
    df = pd.read_csv(dataset_path)
    assert len(df) == 3276
    X = df[FEATURES].apply(pd.to_numeric, errors='raise')
    y = df['Potability'].astype(int)
    _, test, _, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
    assert len(test) == 819
    # Dua input demonstrasi yang pernah dijalankan di aplikasi asli.
    examples = pd.DataFrame([
        [7.2, 195, 21000, 7.1, 330, 420, 14.2, 65, 3.8],
        [7.2, 400, 21000, 7.1, 500, 420, 14.2, 65, 3.8],
    ], columns=FEATURES)
    original_labels = model.predict(examples)
    original_scores = model.predict_proba(examples)
    assert np.array_equal(original_labels, [0, 1]), 'Model tidak cocok dengan contoh demonstrasi asli.'
    assert np.allclose(original_scores[:, 1], [0.4342, 0.65], atol=0.00006, rtol=0)
    original_accuracy = float(np.mean(model.predict(test) == y_test.to_numpy()))
    assert np.isclose(original_accuracy, report['metrics']['Accuracy']), 'Akurasi tidak cocok dengan laporan asli.'
    # Bandingkan output model pada seluruh data uji (termasuk nilai kosong) dan contoh.
    samples = pd.concat([test, examples], ignore_index=True)
    feed = {name: samples[name].to_numpy(dtype=np.float32).reshape(-1, 1) for name in FEATURES}
    labels, probabilities = session.run(None, feed)
    labels = np.asarray(labels).reshape(-1)
    probabilities = np.asarray(probabilities)
    expected_labels = model.predict(samples)
    expected_probabilities = model.predict_proba(samples)
    assert probabilities.shape == expected_probabilities.shape
    mismatches = int(np.sum(labels != expected_labels))
    max_error = float(np.max(np.abs(probabilities - expected_probabilities)))
    print(f'Jumlah sampel pemeriksaan: {len(samples)}')
    print(f'Perbedaan label: {mismatches}')
    print(f'Selisih maksimum skor: {max_error:.9f}')
    if mismatches or max_error > 0.0001:
        raise RuntimeError('Konversi belum memenuhi kriteria kesetaraan. Model ONNX tidak disimpan.')
    assert hashlib.sha256(model_path.read_bytes()).hexdigest() == original_sha
    output = Path(__file__).resolve().parent / 'models'
    output.mkdir(exist_ok=True)
    (output / 'aquacheck_model.onnx').write_bytes(graph.SerializeToString())
    validation = {
        'source_sha256': original_sha, 'features': FEATURES, 'classes': [0, 1],
        'test_samples': len(test), 'demo_samples': len(examples),
        'label_mismatches': mismatches, 'max_probability_difference': max_error,
        'original_accuracy': original_accuracy,
        'onnx_accuracy': float(np.mean(labels[:len(test)] == y_test.to_numpy())),
        'inputs': [i.name for i in session.get_inputs()],
        'outputs': [o.name for o in session.get_outputs()],
        'demo': [{'input': row, 'label': int(label), 'probabilities': scores.tolist()}
                 for row, label, scores in zip(examples.to_dict('records'), labels[-2:], probabilities[-2:])],
        'note': 'Pemeriksaan kesetaraan ONNX CPU dengan pipeline asli; bukan validasi eksternal atau pengujian browser.'
    }
    (output / 'conversion_validation.json').write_text(json.dumps(validation, indent=2), encoding='utf-8')
    print(f'BERHASIL: {output / "aquacheck_model.onnx"}')
    print(f'Laporan: {output / "conversion_validation.json"}')


if __name__ == '__main__':
    main()
