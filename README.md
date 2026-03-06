# Object detection (Fine tuning)

## Описание
Fine-tuning модели YOLO11m для задачи детекции 5 классов животных: Buffalo, Camel, Cow, Elephant, Horse.
Использован датасет **cat Computer Vision Model**: https://universe.roboflow.com/chraug242/cat-uwdxi/dataset/4
5.2 тыс. изображений

## Параметры обучения (CLI)
запуск:
```bash
yolo detect train data=data.yaml model=yolo11m.pt epochs=50 imgsz=640 batch=8 device=0 workers=2
```

## Результаты
* mAP50 (all): 0.815
* mAP50-95: 0.622
* Препроцессинг: 0.3ms
* Инференс: 8.2m

Структура:
```text
Object-detection-Fine-tuning/
├── data/
│   └── data.yaml          # Конфигурация классов и путей
├── models/
│   └── best.pt            # Веса модели
├── src/
│   ├── test_images/       # файлы для тестирования
│   └── inference.py       # скрипт для запуска
├── runs/                  # логи обучения и графики
├── README.md              # описание проекта
└── requirements.txt       # зависимости
```