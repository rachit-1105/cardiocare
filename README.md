# CardioCare

CardioCare is a Django-based heart-health patient management application. It combines a readable patient overview with model-assisted cardiovascular screening, clinical labels for encoded fields, and a polished landing page for explaining the workflow.

> **Medical disclaimer:** Predictions are informational and are not a diagnosis. Clinical decisions must be made by a qualified healthcare professional.

## Features

- Named patient records with 20+ demo entries
- Dashboard with risk summaries, measurements, dates, and patient actions
- Human-readable labels for encoded clinical values such as sex, chest pain, ECG, and thalassemia
- Patient creation, detail, and deletion flows
- TensorFlow/Keras prediction pipeline with persisted imputer and scaler
- Responsive landing page with animated telemetry cards
- Light/dark theme toggle with fully black dark mode
- Clickable heart rate, ECG, and blood-pressure telemetry cards

## Project layout

```text
dbms proj 2/
├── heartapp/              # Django project settings and URLs
├── patients/              # Patient model, views, forms, templates, and styles
├── heart_disease_model.keras
├── imputer.joblib
├── scaler.joblib
├── heart_disease_dataset.csv
└── manage.py
```

## Requirements

- Python 3.12+
- Django 5.2+
- TensorFlow
- scikit-learn
- NumPy, pandas, and joblib

Install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run locally

From the repository root:

```powershell
Copy-Item .env.example .env
Set-Location "dbms proj 2"
python manage.py migrate
python manage.py runserver
```

Open <http://127.0.0.1:8000/>.

The patient dashboard is available at `/dashboard/`, and new records can be added at `/add/`.

To restore the sample dashboard records after creating a fresh database:

```powershell
Set-Location "dbms proj 2"
python manage.py load_demo_patients
```

The command imports 20 repeatable fictional demo records with human-style names
and distinct dates from the bundled `heart_disease_dataset.csv` file. Running it
again updates those records instead of creating duplicates. Use `--count 50` to
load more sample rows.

## Configuration

For local development, set the environment variables from `.env.example`. Never commit a real secret key or production credentials. The included SQLite database is intentionally ignored; migrations create a clean local database.

## Model input

The prediction pipeline uses age, sex, chest pain type, resting blood pressure, cholesterol, fasting blood sugar, resting ECG, maximum heart rate, exercise-induced angina, ST depression, ST slope, major vessels, and thalassemia. The interface displays clinical labels while retaining numeric values internally for model compatibility.
