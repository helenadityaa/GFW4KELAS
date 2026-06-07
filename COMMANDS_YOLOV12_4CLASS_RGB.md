# YOLOv12 4-Class VV/VH RGB Commands

Jalankan dari root project:

```powershell
Set-Location "E:\FILEALE\RUNGFWYOLO_4KELAS"
```

Kalau ingin pakai virtual environment baru:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Kalau aktivasi venv ditolak:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Prepare Dataset 4-Class, VV + VH Jadi Satu RGB

```powershell
python yolo_new_gen\prepare_data.py --metadata new\metadata\metadata_with_vv_vh_gfw_ais_identity.csv --image-dir new\Patch --output-dir yolo_new_gen\dataset_yolo_det_128_4class_vv_vh_rgb --imgsz 128 --split-group scene_patch --combine-vv-vh
```

Label:

```text
0 = Fishing
1 = Cargo
2 = Bunker
3 = Passenger
```

RGB:

```text
R = VV
G = VH
B = mean(VV, VH)
```

## Cek Dataset

```powershell
python -c "import pandas as pd; m=pd.read_csv('yolo_new_gen/dataset_yolo_det_128_4class_vv_vh_rgb/split_manifest.csv'); print(m.groupby(['split','label']).size().to_string()); print('leaked_groups=', int((m.groupby('split_group')['split'].nunique()>1).sum())); print(m['image_mode'].value_counts().to_string())"
```

```powershell
Get-Content yolo_new_gen\dataset_yolo_det_128_4class_vv_vh_rgb\data.yaml
```

## Training YOLOv12n

```powershell
python yolo_new_gen\train_yolo.py --version 12 --variant n --task detect --data yolo_new_gen\dataset_yolo_det_128_4class_vv_vh_rgb\data.yaml --epochs 50 --imgsz 128 --batch 16 --device auto --patience 300 --output runs\detect\YOLOV12N_128_E50_B16_4class_VV_VH_RGB
```

Kalau CPU/GPU kehabisan memory, turunkan batch:

```powershell
python yolo_new_gen\train_yolo.py --version 12 --variant n --task detect --data yolo_new_gen\dataset_yolo_det_128_4class_vv_vh_rgb\data.yaml --epochs 50 --imgsz 128 --batch 8 --device auto --patience 300 --output runs\detect\YOLOV12N_128_E50_B8_4class_VV_VH_RGB
```
