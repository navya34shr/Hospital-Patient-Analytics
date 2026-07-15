CREATE DATABASE IF NOT EXISTS hospital_patient_portal;
USE hospital_patient_portal;

CREATE TABLE IF NOT EXISTS patients (
  id INT AUTO_INCREMENT PRIMARY KEY,
  patient_code VARCHAR(20) NOT NULL UNIQUE,
  full_name VARCHAR(120) NOT NULL,
  age TINYINT UNSIGNED NOT NULL,
  gender ENUM('Female','Male','Other') NOT NULL,
  department VARCHAR(80) NOT NULL,
  diagnosis VARCHAR(160) NOT NULL,
  admission_date DATE NOT NULL,
  discharge_date DATE NULL,
  status ENUM('Admitted','Discharged','Critical') NOT NULL DEFAULT 'Admitted',
  risk_score DECIMAL(5,2) NOT NULL DEFAULT 0,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_patients_department ON patients(department);
CREATE INDEX idx_patients_status ON patients(status);
