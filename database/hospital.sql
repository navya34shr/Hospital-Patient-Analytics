SOURCE schema.sql;
INSERT INTO patients (patient_code,full_name,age,gender,department,diagnosis,admission_date,discharge_date,status,risk_score) VALUES
('HP-1001','Aarav Sharma',42,'Male','Cardiology','Hypertension','2026-07-02',NULL,'Admitted',72),
('HP-1002','Diya Patel',29,'Female','Neurology','Migraine','2026-07-03','2026-07-06','Discharged',24),
('HP-1003','Kabir Singh',67,'Male','Orthopedics','Hip fracture','2026-07-04',NULL,'Critical',88),
('HP-1004','Ananya Rao',51,'Female','Cardiology','Arrhythmia','2026-07-05',NULL,'Admitted',61),
('HP-1005','Vihaan Mehta',36,'Male','General Medicine','Diabetes','2026-07-06','2026-07-10','Discharged',39);
