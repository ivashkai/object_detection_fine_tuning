import os
from ultralytics import YOLO

model = YOLO('../models/best.pt')
test_path = 'test_images'

results = model.predict(
    source=[os.path.join(test_path, f) for f in os.listdir(test_path)],
    imgsz=640,
    conf=0.5,
    save=True # путь: runs/detect/predict
)