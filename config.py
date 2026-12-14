import os

class Config:
    BASE_DIR = os.environ.get("BASE_DIR", os.path.dirname(os.path.abspath(__file__)))
    MODEL_PATH = os.path.join(BASE_DIR, "models", "best.pt")
    DB_PATH = os.path.join(BASE_DIR, "database", "fracture_ai.db")
    UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")
    OUTPUT_FOLDER = os.path.join(BASE_DIR, "static", "outputs")
    REPORTS_FOLDER = os.path.join(BASE_DIR, "reports")
    ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}
    CONF_THRESHOLD = 0.25
    SECRET_KEY = os.environ.get("SECRET_KEY", "fracture-ai-secret-key")
