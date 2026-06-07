# YOLOv12 3-Class Commands

Jalankan dari root project:

```powershell
Set-Location "E:\FILEALE\GFWRUNYOLO-main"
.\.venv\Scripts\Activate.ps1
```

Kalau aktivasi venv ditolak:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Prepare Dataset 3-Class, VV + VH, Scene-Patch Split

```powershell
python yolo_new_gen\prepare_data.py --output-dir yolo_new_gen\dataset_yolo_det_128_3class --imgsz 128 --image-columns patch,patch_vh_actual_file --split-group scene_patch
```

## Cek Split dan Anti-Leakage

```powershell
python -c "import pandas as pd; m=pd.read_csv('yolo_new_gen/dataset_yolo_det_128_3class/split_manifest.csv'); leaks=m.groupby('split_group')['split'].nunique(); print('leaked_groups=', int((leaks>1).sum())); print(m.groupby(['split','label']).size().to_string()); print(m['image_column'].value_counts().to_string())"
```

Label:

```text
0 = Fishing
1 = Bunker
2 = Cargo
```

## Training YOLOv12n

```powershell
python yolo_new_gen\train_yolo.py --version 12 --variant n --task detect --data yolo_new_gen/dataset_yolo_det_128_3class/data.yaml --epochs 50 --imgsz 128 --batch 16 --device auto --patience 300 --output runs/detect/YOLOV12N_128_E50_B16_3class_scenePatch_VV_VH
python yolo_new_gen\train_yolo.py --version 12 --variant n --task detect --data yolo_new_gen/dataset_yolo_det_128_3class/data.yaml --epochs 100 --imgsz 128 --batch 16 --device auto --patience 300 --output runs/detect/YOLOV12N_128_E100_B16_3class_scenePatch_VV_VH
python yolo_new_gen\train_yolo.py --version 12 --variant n --task detect --data yolo_new_gen/dataset_yolo_det_128_3class/data.yaml --epochs 150 --imgsz 128 --batch 16 --device auto --patience 300 --output runs/detect/YOLOV12N_128_E150_B16_3class_scenePatch_VV_VH
python yolo_new_gen\train_yolo.py --version 12 --variant n --task detect --data yolo_new_gen/dataset_yolo_det_128_3class/data.yaml --epochs 200 --imgsz 128 --batch 16 --device auto --patience 300 --output runs/detect/YOLOV12N_128_E200_B16_3class_scenePatch_VV_VH
```

## Training YOLOv12s

```powershell
python yolo_new_gen\train_yolo.py --version 12 --variant s --task detect --data yolo_new_gen/dataset_yolo_det_128_3class/data.yaml --epochs 50 --imgsz 128 --batch 16 --device auto --patience 300 --output runs/detect/YOLOV12S_128_E50_B16_3class_scenePatch_VV_VH
python yolo_new_gen\train_yolo.py --version 12 --variant s --task detect --data yolo_new_gen/dataset_yolo_det_128_3class/data.yaml --epochs 100 --imgsz 128 --batch 16 --device auto --patience 300 --output runs/detect/YOLOV12S_128_E100_B16_3class_scenePatch_VV_VH
python yolo_new_gen\train_yolo.py --version 12 --variant s --task detect --data yolo_new_gen/dataset_yolo_det_128_3class/data.yaml --epochs 150 --imgsz 128 --batch 16 --device auto --patience 300 --output runs/detect/YOLOV12S_128_E150_B16_3class_scenePatch_VV_VH
python yolo_new_gen\train_yolo.py --version 12 --variant s --task detect --data yolo_new_gen/dataset_yolo_det_128_3class/data.yaml --epochs 200 --imgsz 128 --batch 16 --device auto --patience 300 --output runs/detect/YOLOV12S_128_E200_B16_3class_scenePatch_VV_VH
```

## Training YOLOv12m

```powershell
python yolo_new_gen\train_yolo.py --version 12 --variant m --task detect --data yolo_new_gen/dataset_yolo_det_128_3class/data.yaml --epochs 50 --imgsz 128 --batch 16 --device auto --patience 300 --output runs/detect/YOLOV12M_128_E50_B16_3class_scenePatch_VV_VH
python yolo_new_gen\train_yolo.py --version 12 --variant m --task detect --data yolo_new_gen/dataset_yolo_det_128_3class/data.yaml --epochs 100 --imgsz 128 --batch 16 --device auto --patience 300 --output runs/detect/YOLOV12M_128_E100_B16_3class_scenePatch_VV_VH
python yolo_new_gen\train_yolo.py --version 12 --variant m --task detect --data yolo_new_gen/dataset_yolo_det_128_3class/data.yaml --epochs 150 --imgsz 128 --batch 16 --device auto --patience 300 --output runs/detect/YOLOV12M_128_E150_B16_3class_scenePatch_VV_VH
python yolo_new_gen\train_yolo.py --version 12 --variant m --task detect --data yolo_new_gen/dataset_yolo_det_128_3class/data.yaml --epochs 200 --imgsz 128 --batch 16 --device auto --patience 300 --output runs/detect/YOLOV12M_128_E200_B16_3class_scenePatch_VV_VH
```

## Training YOLOv12x

```powershell
python yolo_new_gen\train_yolo.py --version 12 --variant x --task detect --data yolo_new_gen/dataset_yolo_det_128_3class/data.yaml --epochs 50 --imgsz 128 --batch 16 --device auto --patience 300 --output runs/detect/YOLOV12X_128_E50_B16_3class_scenePatch_VV_VH
python yolo_new_gen\train_yolo.py --version 12 --variant x --task detect --data yolo_new_gen/dataset_yolo_det_128_3class/data.yaml --epochs 100 --imgsz 128 --batch 16 --device auto --patience 300 --output runs/detect/YOLOV12X_128_E100_B16_3class_scenePatch_VV_VH
python yolo_new_gen\train_yolo.py --version 12 --variant x --task detect --data yolo_new_gen/dataset_yolo_det_128_3class/data.yaml --epochs 150 --imgsz 128 --batch 16 --device auto --patience 300 --output runs/detect/YOLOV12X_128_E150_B16_3class_scenePatch_VV_VH
python yolo_new_gen\train_yolo.py --version 12 --variant x --task detect --data yolo_new_gen/dataset_yolo_det_128_3class/data.yaml --epochs 200 --imgsz 128 --batch 16 --device auto --patience 300 --output runs/detect/YOLOV12X_128_E200_B16_3class_scenePatch_VV_VH
```

## Training YOLOv12l

```powershell
python yolo_new_gen\train_yolo.py --version 12 --variant l --task detect --data yolo_new_gen/dataset_yolo_det_128_3class/data.yaml --epochs 50 --imgsz 128 --batch 16 --device auto --patience 300 --output runs/detect/YOLOV12L_128_E50_B16_3class_scenePatch_VV_VH
python yolo_new_gen\train_yolo.py --version 12 --variant l --task detect --data yolo_new_gen/dataset_yolo_det_128_3class/data.yaml --epochs 100 --imgsz 128 --batch 16 --device auto --patience 300 --output runs/detect/YOLOV12L_128_E100_B16_3class_scenePatch_VV_VH
python yolo_new_gen\train_yolo.py --version 12 --variant l --task detect --data yolo_new_gen/dataset_yolo_det_128_3class/data.yaml --epochs 150 --imgsz 128 --batch 16 --device auto --patience 300 --output runs/detect/YOLOV12L_128_E150_B16_3class_scenePatch_VV_VH
python yolo_new_gen\train_yolo.py --version 12 --variant l --task detect --data yolo_new_gen/dataset_yolo_det_128_3class/data.yaml --epochs 200 --imgsz 128 --batch 16 --device auto --patience 300 --output runs/detect/YOLOV12L_128_E200_B16_3class_scenePatch_VV_VH
```

## Predict YOLOv12n

```powershell
python yolo_new_gen\predict_yolo.py --model runs/detect/YOLOV12N_128_E50_B16_3class_scenePatch_VV_VH/weights/best.pt --source yolo_new_gen/dataset_yolo_det_128_3class/test/images --conf 0.25 --device auto --output predictions/YOLOV12N_128_E50_B16_3class_scenePatch_VV_VH
python yolo_new_gen\predict_yolo.py --model runs/detect/YOLOV12N_128_E100_B16_3class_scenePatch_VV_VH/weights/best.pt --source yolo_new_gen/dataset_yolo_det_128_3class/test/images --conf 0.25 --device auto --output predictions/YOLOV12N_128_E100_B16_3class_scenePatch_VV_VH
python yolo_new_gen\predict_yolo.py --model runs/detect/YOLOV12N_128_E150_B16_3class_scenePatch_VV_VH/weights/best.pt --source yolo_new_gen/dataset_yolo_det_128_3class/test/images --conf 0.25 --device auto --output predictions/YOLOV12N_128_E150_B16_3class_scenePatch_VV_VH
python yolo_new_gen\predict_yolo.py --model runs/detect/YOLOV12N_128_E200_B16_3class_scenePatch_VV_VH/weights/best.pt --source yolo_new_gen/dataset_yolo_det_128_3class/test/images --conf 0.25 --device auto --output predictions/YOLOV12N_128_E200_B16_3class_scenePatch_VV_VH
```

## Predict YOLOv12s

```powershell
python yolo_new_gen\predict_yolo.py --model runs/detect/YOLOV12S_128_E50_B16_3class_scenePatch_VV_VH/weights/best.pt --source yolo_new_gen/dataset_yolo_det_128_3class/test/images --conf 0.25 --device auto --output predictions/YOLOV12S_128_E50_B16_3class_scenePatch_VV_VH
python yolo_new_gen\predict_yolo.py --model runs/detect/YOLOV12S_128_E100_B16_3class_scenePatch_VV_VH/weights/best.pt --source yolo_new_gen/dataset_yolo_det_128_3class/test/images --conf 0.25 --device auto --output predictions/YOLOV12S_128_E100_B16_3class_scenePatch_VV_VH
python yolo_new_gen\predict_yolo.py --model runs/detect/YOLOV12S_128_E150_B16_3class_scenePatch_VV_VH/weights/best.pt --source yolo_new_gen/dataset_yolo_det_128_3class/test/images --conf 0.25 --device auto --output predictions/YOLOV12S_128_E150_B16_3class_scenePatch_VV_VH
python yolo_new_gen\predict_yolo.py --model runs/detect/YOLOV12S_128_E200_B16_3class_scenePatch_VV_VH/weights/best.pt --source yolo_new_gen/dataset_yolo_det_128_3class/test/images --conf 0.25 --device auto --output predictions/YOLOV12S_128_E200_B16_3class_scenePatch_VV_VH
```

## Predict YOLOv12m

```powershell
python yolo_new_gen\predict_yolo.py --model runs/detect/YOLOV12M_128_E50_B16_3class_scenePatch_VV_VH/weights/best.pt --source yolo_new_gen/dataset_yolo_det_128_3class/test/images --conf 0.25 --device auto --output predictions/YOLOV12M_128_E50_B16_3class_scenePatch_VV_VH
python yolo_new_gen\predict_yolo.py --model runs/detect/YOLOV12M_128_E100_B16_3class_scenePatch_VV_VH/weights/best.pt --source yolo_new_gen/dataset_yolo_det_128_3class/test/images --conf 0.25 --device auto --output predictions/YOLOV12M_128_E100_B16_3class_scenePatch_VV_VH
python yolo_new_gen\predict_yolo.py --model runs/detect/YOLOV12M_128_E150_B16_3class_scenePatch_VV_VH/weights/best.pt --source yolo_new_gen/dataset_yolo_det_128_3class/test/images --conf 0.25 --device auto --output predictions/YOLOV12M_128_E150_B16_3class_scenePatch_VV_VH
python yolo_new_gen\predict_yolo.py --model runs/detect/YOLOV12M_128_E200_B16_3class_scenePatch_VV_VH/weights/best.pt --source yolo_new_gen/dataset_yolo_det_128_3class/test/images --conf 0.25 --device auto --output predictions/YOLOV12M_128_E200_B16_3class_scenePatch_VV_VH
```

## Predict YOLOv12x

```powershell
python yolo_new_gen\predict_yolo.py --model runs/detect/YOLOV12X_128_E50_B16_3class_scenePatch_VV_VH/weights/best.pt --source yolo_new_gen/dataset_yolo_det_128_3class/test/images --conf 0.25 --device auto --output predictions/YOLOV12X_128_E50_B16_3class_scenePatch_VV_VH
python yolo_new_gen\predict_yolo.py --model runs/detect/YOLOV12X_128_E100_B16_3class_scenePatch_VV_VH/weights/best.pt --source yolo_new_gen/dataset_yolo_det_128_3class/test/images --conf 0.25 --device auto --output predictions/YOLOV12X_128_E100_B16_3class_scenePatch_VV_VH
python yolo_new_gen\predict_yolo.py --model runs/detect/YOLOV12X_128_E150_B16_3class_scenePatch_VV_VH/weights/best.pt --source yolo_new_gen/dataset_yolo_det_128_3class/test/images --conf 0.25 --device auto --output predictions/YOLOV12X_128_E150_B16_3class_scenePatch_VV_VH
python yolo_new_gen\predict_yolo.py --model runs/detect/YOLOV12X_128_E200_B16_3class_scenePatch_VV_VH/weights/best.pt --source yolo_new_gen/dataset_yolo_det_128_3class/test/images --conf 0.25 --device auto --output predictions/YOLOV12X_128_E200_B16_3class_scenePatch_VV_VH
```

## Predict YOLOv12l

```powershell
python yolo_new_gen\predict_yolo.py --model runs/detect/YOLOV12L_128_E50_B16_3class_scenePatch_VV_VH/weights/best.pt --source yolo_new_gen/dataset_yolo_det_128_3class/test/images --conf 0.25 --device auto --output predictions/YOLOV12L_128_E50_B16_3class_scenePatch_VV_VH
python yolo_new_gen\predict_yolo.py --model runs/detect/YOLOV12L_128_E100_B16_3class_scenePatch_VV_VH/weights/best.pt --source yolo_new_gen/dataset_yolo_det_128_3class/test/images --conf 0.25 --device auto --output predictions/YOLOV12L_128_E100_B16_3class_scenePatch_VV_VH
python yolo_new_gen\predict_yolo.py --model runs/detect/YOLOV12L_128_E150_B16_3class_scenePatch_VV_VH/weights/best.pt --source yolo_new_gen/dataset_yolo_det_128_3class/test/images --conf 0.25 --device auto --output predictions/YOLOV12L_128_E150_B16_3class_scenePatch_VV_VH
python yolo_new_gen\predict_yolo.py --model runs/detect/YOLOV12L_128_E200_B16_3class_scenePatch_VV_VH/weights/best.pt --source yolo_new_gen/dataset_yolo_det_128_3class/test/images --conf 0.25 --device auto --output predictions/YOLOV12L_128_E200_B16_3class_scenePatch_VV_VH
```
