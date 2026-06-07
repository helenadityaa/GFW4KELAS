# OpenSARShip YOLOv12 Ship Detection

Repository ini berisi pipeline YOLO untuk deteksi kapal pada citra SAR OpenSARShip. Fokus utama project ini adalah training dan evaluasi YOLOv12 varian N, S, M, X, dan L.

## Struktur Project YOLO

```text
.
|-- labels.py                         # Mapping kelas kapal
|-- requirements.txt                  # Dependency khusus YOLO
|-- yolo12n.pt                        # Weight YOLOv12-N lokal, tidak ikut GitHub
|-- yolo12s.pt                        # Weight YOLOv12-S lokal, tidak ikut GitHub
|-- yolo12m.pt                        # Weight YOLOv12-M lokal, tidak ikut GitHub
|-- yolo12x.pt                        # Weight YOLOv12-X lokal, tidak ikut GitHub
|-- yolo12l.pt                        # Weight YOLOv12-L lokal, tidak ikut GitHub
|-- new/
|   |-- Patch/                        # Source gambar TIFF untuk deteksi object
|   `-- metadata/
|       `-- metadata_with_vv_vh_gfw_ais_identity.csv
|-- yolo_exp/
|   `-- bbox_utils.py                 # Helper bounding box dan konversi YOLO
|-- yolo_new_gen/
|   |-- prepare_data.py               # Membuat dataset YOLO detection
|   |-- train_yolo.py                 # Script utama training YOLO
|   |-- train_yolo_det.py             # Wrapper training detection
|   |-- predict_yolo.py               # Prediksi dan visualisasi YOLO
|   |-- compare_experiments.py        # Komparasi eksperimen sederhana
|   `-- dataset_yolo_det_128_2class/  # Dataset lokal, tidak ikut GitHub
`-- runs/detect/                      # Output training lokal, tidak ikut GitHub
```

## Instalasi

Disarankan menggunakan virtual environment.

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

Dependency pada `requirements.txt` sudah difokuskan untuk YOLO saja:

- `ultralytics`, `torch`, `torchvision` untuk training dan inference YOLO
- `numpy`, `pandas`, `scikit-learn`, `tifffile`, `Pillow`, `opencv-python` untuk data preparation dan prediksi
- `matplotlib`, `seaborn` untuk plot dan ringkasan eksperimen

## Kelas Dataset

Mapping kelas ada di `labels.py`.

| ID | Kelas |
|---:|---|
| 0 | Fishing |
| 1 | Non Fishing |

## Dataset YOLO

Dataset lokal yang dipakai untuk eksperimen berada di:

```text
yolo_new_gen/dataset_yolo_det_128_2class/
|-- data.yaml
|-- train/
|   |-- images/
|   `-- labels/
|-- val/
|   |-- images/
|   `-- labels/
`-- test/
    |-- images/
    `-- labels/
```

Isi `data.yaml`:

```yaml
path: "E:/FILEALE/RUNGFWYOLO/yolo_new_gen/dataset_yolo_det_128_2class"
train: train/images
val: val/images
test: test/images
nc: 2
names:
  0: Fishing
  1: Non Fishing
```

Jumlah data lokal yang sudah dicek setelah rebuild dari `metadata_with_vv_vh_gfw_ais_identity.csv` dan `new/Patch`:

| Split | Images | Labels |
|---|---:|---:|
| Train | 302 | 302 |
| Validation | 65 | 65 |
| Test | 65 | 65 |

Distribusi kelas lokal:

| Split | Fishing | Non Fishing |
|---|---:|---:|
| Train | 162 | 140 |
| Validation | 35 | 30 |
| Test | 35 | 30 |

## Membuat Dataset Dari Awal

File yang diperlukan jika dataset YOLO ingin dibuat ulang:

- `new/metadata/metadata_with_vv_vh_gfw_ais_identity.csv`
- folder SAR TIFF `new/Patch/`
- `labels.py`
- `yolo_exp/bbox_utils.py`
- `yolo_new_gen/prepare_data.py`

Contoh command:

```powershell
python yolo_new_gen/prepare_data.py --output-dir yolo_new_gen/dataset_yolo_det_128_2class --imgsz 128
```

Default script sudah memakai metadata `new/metadata/metadata_with_vv_vh_gfw_ais_identity.csv`, gambar dari `new/Patch`, kolom gambar `patch`, split 70% train, 15% validation, 15% test, dan 2 kelas: Fishing serta Non Fishing. Bunker dan Cargo dipetakan menjadi Non Fishing.

## Training YOLOv12

Script utama:

```text
yolo_new_gen/train_yolo.py
```

Parameter penting:

- `--version 12`
- `--variant n`, `s`, `m`, `x`, atau `l`
- `--task detect`
- `--data yolo_new_gen/dataset_yolo_det_128_2class/data.yaml`
- `--epochs 50`, `100`, atau `150`
- `--imgsz 128`
- `--batch 16`
- `--output runs/detect/<nama_run>`

Contoh training YOLOv12-N 50 epoch:

```powershell
python yolo_new_gen/train_yolo.py --version 12 --variant n --task detect --data yolo_new_gen/dataset_yolo_det_128_2class/data.yaml --epochs 50 --imgsz 128 --batch 16 --output runs/detect/YOLOV12N_128_E50_B16_2class
```

Contoh menjalankan semua varian N, S, M, X, L untuk epoch 50, 100, dan 150:

```powershell
foreach ($variant in "n","s","m","x","l") {
  foreach ($epoch in 50,100,150) {
    $name = "YOLOV12$($variant.ToUpper())_128_E$($epoch)_B16_2class"
    python yolo_new_gen/train_yolo.py --version 12 --variant $variant --task detect --data yolo_new_gen/dataset_yolo_det_128_2class/data.yaml --epochs $epoch --imgsz 128 --batch 16 --output "runs/detect/$name"
  }
}
```

Jika varian besar seperti X atau L kehabisan GPU memory, turunkan batch:

```powershell
--batch 8
```

atau:

```powershell
--batch 4
```

## Status Eksperimen Lokal

Berdasarkan folder `runs/detect` yang ada di workspace lokal:

| Model | 50 Epoch | 100 Epoch | 150 Epoch |
|---|---|---|---|
| YOLOv12-N | selesai | selesai | selesai |
| YOLOv12-S | selesai | selesai | folder ada, tetapi `results.csv` baru 3 row |
| YOLOv12-M | selesai | selesai | belum ada |
| YOLOv12-X | selesai | selesai | belum ada |
| YOLOv12-L | selesai | selesai | belum ada |

Output penting dari setiap training:

- `args.yaml`
- `results.csv`
- `weights/best.pt`
- `weights/last.pt`
- `results.png`
- `confusion_matrix.png`
- `confusion_matrix_normalized.png`
- `BoxF1_curve.png`
- `BoxP_curve.png`
- `BoxPR_curve.png`
- `BoxR_curve.png`

## Prediksi YOLO

Contoh prediksi memakai model terbaik:

```powershell
python yolo_new_gen/predict_yolo.py --model runs/detect/YOLOV12N_128_E50_B16_2class/weights/best.pt --source yolo_new_gen/dataset_yolo_det_128_2class/test/images --conf 0.25 --device 0 --output predictions/yolov12n_test_2class
```

Script `predict_yolo.py` memproses seluruh gambar yang ditemukan pada folder sumber.

## Catatan Untuk Push GitHub

File besar dan data lokal sudah diabaikan oleh `.gitignore`, termasuk:

- `*.pt`
- `metadata.csv`
- `new/Patch/`
- `**/dataset_yolo*/`
- `**/runs/`
- file gambar seperti `*.png`, `*.jpg`, `*.tif`

Jadi yang dipush ke GitHub adalah source code dan dokumentasi. Dataset, weight YOLO, dan hasil training perlu disimpan terpisah atau menggunakan Git LFS jika ingin ikut direkam.
