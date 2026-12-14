# FractureAI — Bone Fracture Detection & Medical Reporting Prototype

An end-to-end Healthcare AI prototype for automated **bone fracture detection, localization, and clinical reporting** from orthopedic X-ray images, powered by **YOLO11**, **Flask**, **SQLite**, and automated **PDF/Word** report generation.

---

## Overview

FractureAI demonstrates a complete medical imaging workflow—taking an orthopedic radiograph from initial upload through deep-learning inference to an archived, exportable clinical report.

### Key Capabilities
- **Automated Fracture Localization:** Trained **YOLO11** (`best.pt`) on the **FracAtlas** dataset at `640×640` resolution for `100` epochs to detect and localize bone fractures with bounding boxes and confidence scores.
- **Interactive Web Interface:** Full-stack **Flask** web application supporting X-ray image uploads and real-time side-by-side comparison between original and annotated radiographs.
- **Patient & Report Archiving:** Integrated **SQLite** database enabling fast lookup and retrieval by **Patient ID** or **Report ID**.
- **Automated Clinical Reporting:** Generates structured medical reports in both **PDF** (via **ReportLab**) and **Word (`.docx`)** (via **python-docx**) formats.

---

## System Architecture

```text
[Orthopedic X-Ray Upload]
          │
          ▼
  [Flask Web Server] ──► [YOLO11 Inference Engine (best.pt, 640×640)]
          │                              │
          │                              ▼
          │               [Bounding Boxes + Confidence Scores]
          │                              │
          ▼                              ▼
  [Side-by-Side UI] ◄────── [Annotated X-Ray Output]
          │
          ├──► [SQLite Database (Patient ID / Report ID Archive)]
          └──► [Report Generator: PDF (ReportLab) & DOCX (python-docx)]
```

---

## Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Deep Learning / Vision** | PyTorch, Ultralytics YOLO11 |
| **Dataset** | FracAtlas (640×640, 100 epochs) |
| **Backend & Web UI** | Python, Flask |
| **Database** | SQLite |
| **Document Generation** | ReportLab (PDF), python-docx (`.docx`) |

---

## Disclaimer

> **Clinical Note:** This project is a proof-of-capability research prototype built on a public dataset and is intended for educational and demonstration purposes only—not for standalone clinical diagnosis.

---

## Author

**Abdelghany Omar**  
IT & Data Center Manager | M.Sc. Researcher in AI & Information Security | Healthcare AI  
- [LinkedIn](https://www.linkedin.com/in/abdelghany-omar) | [GitHub](https://github.com/Eng-AbdelghanyOmar)
