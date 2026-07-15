# CareView — AI-Powered Hospital Patient Analytics Portal

A Flask and MySQL patient operations portal with Chart.js dashboards, data-quality utilities, and a baseline machine-learning pipeline for readmission-risk modelling.

## Quick start

1. Create a virtual environment and install dependencies: `pip install -r requirements.txt`.
2. Create the database: `mysql -u root -p < database/schema.sql` then `mysql -u root -p hospital_patient_portal < database/hospital.sql`.
3. Start securely with `powershell -ExecutionPolicy Bypass -File .\run.ps1`; it prompts for the MySQL password without saving it. Alternatively set `MYSQL_HOST`, `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_DATABASE`, and `SECRET_KEY` yourself.
4. Open `http://127.0.0.1:5000`.

## Project areas

- `models/patient.py`: MySQL repository and dashboard aggregations.
- `analytics/`: generation, cleaning, EDA, import, modelling, and report helpers.
- `database/`: MySQL schema and sample CSV data.
- `powerbi/`: Power BI hand-off instructions; the `.pbix` file must be produced with Power BI Desktop.

## Production notes

Add real authentication/authorization, CSRF protection, database migrations, encrypted backups, audit logging, validation policies, and clinical governance before using patient data in a production environment. The included data and risk model scaffold are demonstration-only and must not inform clinical decisions.
