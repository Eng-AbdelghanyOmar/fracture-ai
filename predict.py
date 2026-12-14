import json
import os
from ultralytics import YOLO
from config import Config

_model = None

def get_model():
    global _model
    if _model is None:
        if not os.path.exists(Config.MODEL_PATH):
            raise FileNotFoundError(f"Model file not found at: {Config.MODEL_PATH}")
        _model = YOLO(Config.MODEL_PATH)
    return _model

def run_fracture_inference(image_path, output_path, conf=Config.CONF_THRESHOLD):
    model = get_model()
    results = model.predict(source=image_path, conf=conf, imgsz=640, verbose=False)
    res = results[0]

    annotated_img = res.plot()
    import cv2
    cv2.imwrite(output_path, annotated_img)

    detections = []
    max_conf = 0.0
    if res.boxes is not None and len(res.boxes) > 0:
        for box in res.boxes:
            c = float(box.conf[0].item())
            cls_id = int(box.cls[0].item())
            label = res.names.get(cls_id, str(cls_id))
            bbox = [round(float(x), 2) for x in box.xyxy[0].tolist()]
            detections.append({
                "label": label,
                "confidence": round(c, 4),
                "bbox": bbox
            })
            if c > max_conf:
                max_conf = c

    return {
        "fracture_detected": 1 if len(detections) > 0 else 0,
        "max_confidence": round(max_conf, 4) if len(detections) > 0 else 0.0,
        "detections_json": json.dumps(detections, ensure_ascii=False)
    }
