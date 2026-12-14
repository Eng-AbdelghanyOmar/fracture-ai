import os
import uuid
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, send_from_directory, flash
from config import Config
from predict import run_fracture_inference

app = Flask(
    __name__,
    template_folder=os.path.join(Config.BASE_DIR, "templates"),
    static_folder=os.path.join(Config.BASE_DIR, "static")
)
app.secret_key = Config.SECRET_KEY

def get_db_connection():
    conn = sqlite3.connect(Config.DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in Config.ALLOWED_EXTENSIONS

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        patient_id = request.form.get("patient_id", "").strip()
        report_id = request.form.get("report_id", "").strip() or f"RPT-{uuid.uuid4().hex[:8].upper()}"
        file = request.files.get("xray_image")

        if not patient_id or not file or file.filename == "":
            flash("يرجى إدخال رقم المريض واختيار صورة أشعة صالحة.")
            return redirect(request.url)

        if not allowed_file(file.filename):
            flash("الصيغ المسموحة فقط هي JPG و JPEG و PNG.")
            return redirect(request.url)

        ext = file.filename.rsplit(".", 1)[1].lower()
        unique_name = f"{uuid.uuid4().hex}.{ext}"
        upload_path = os.path.join(Config.UPLOAD_FOLDER, unique_name)
        output_path = os.path.join(Config.OUTPUT_FOLDER, unique_name)
        file.save(upload_path)

        result = run_fracture_inference(upload_path, output_path)

        conn = get_db_connection()
        conn.execute(
            """INSERT INTO predictions
               (patient_id, report_id, image_filename, annotated_filename, fracture_detected, max_confidence, detections_json)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (
                patient_id,
                report_id,
                unique_name,
                unique_name,
                result["fracture_detected"],
                result["max_confidence"],
                result["detections_json"]
            )
        )
        conn.commit()
        conn.close()

        return redirect(url_for("view_report", report_id=report_id))

    query = request.args.get("q", "").strip()
    conn = get_db_connection()
    if query:
        records = conn.execute(
            "SELECT * FROM predictions WHERE patient_id LIKE ? OR report_id LIKE ? ORDER BY created_at DESC",
            (f"%{query}%", f"%{query}%")
        ).fetchall()
    else:
        records = conn.execute("SELECT * FROM predictions ORDER BY created_at DESC LIMIT 20").fetchall()
    conn.close()

    return render_template("index.html", records=records, query=query)

@app.route("/report/<report_id>")
def view_report(report_id):
    conn = get_db_connection()
    record = conn.execute("SELECT * FROM predictions WHERE report_id = ?", (report_id,)).fetchone()
    conn.close()
    if not record:
        return "التقرير غير موجود", 404
    return render_template("report.html", record=record)

@app.route("/files/uploads/<filename>")
def uploaded_file(filename):
    return send_from_directory(Config.UPLOAD_FOLDER, filename)

@app.route("/files/outputs/<filename>")
def output_file(filename):
    return send_from_directory(Config.OUTPUT_FOLDER, filename)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
