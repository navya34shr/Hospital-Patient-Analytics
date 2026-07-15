from contextlib import contextmanager
import mysql.connector


class PatientRepository:
    def __init__(self, config): self.config = config

    @contextmanager
    def connection(self):
        conn = mysql.connector.connect(host=self.config["MYSQL_HOST"], port=self.config["MYSQL_PORT"], user=self.config["MYSQL_USER"], password=self.config["MYSQL_PASSWORD"], database=self.config["MYSQL_DATABASE"])
        try: yield conn
        finally: conn.close()

    def _query(self, sql, values=(), one=False):
        with self.connection() as conn:
            cur = conn.cursor(dictionary=True); cur.execute(sql, values)
            result = cur.fetchone() if one else cur.fetchall()
            conn.commit(); cur.close(); return result

    def list(self, search="", limit=None):
        sql = "SELECT * FROM patients WHERE full_name LIKE %s OR patient_code LIKE %s ORDER BY admission_date DESC"
        vals = (f"%{search}%", f"%{search}%")
        if limit: sql += " LIMIT %s"; vals += (limit,)
        return self._query(sql, vals)

    def get(self, patient_id): return self._query("SELECT * FROM patients WHERE id=%s", (patient_id,), True)
    def create(self, d):
        return self._query("INSERT INTO patients (patient_code,full_name,age,gender,department,diagnosis,admission_date,discharge_date,status,risk_score) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)", self._values(d))
    def update(self, patient_id, d):
        return self._query("UPDATE patients SET patient_code=%s,full_name=%s,age=%s,gender=%s,department=%s,diagnosis=%s,admission_date=%s,discharge_date=%s,status=%s,risk_score=%s WHERE id=%s", self._values(d)+(patient_id,))
    def delete(self, patient_id): return self._query("DELETE FROM patients WHERE id=%s", (patient_id,))
    def _values(self, d): return tuple(d.get(k) or None for k in ("patient_code","full_name","age","gender","department","diagnosis","admission_date","discharge_date","status","risk_score"))
    def metrics(self):
        row = self._query("SELECT COUNT(*) total, SUM(status='Admitted') admitted, SUM(status='Discharged') discharged, ROUND(AVG(risk_score),1) avg_risk FROM patients", one=True) or {}
        return {k: row.get(k) or 0 for k in ("total", "admitted", "discharged", "avg_risk")}
    def analytics(self):
        by_department = self._query("SELECT department label, COUNT(*) value FROM patients GROUP BY department ORDER BY value DESC")
        by_status = self._query("SELECT status label, COUNT(*) value FROM patients GROUP BY status")
        risk = self._query("SELECT CASE WHEN risk_score < 35 THEN 'Low' WHEN risk_score < 70 THEN 'Medium' ELSE 'High' END label, COUNT(*) value FROM patients GROUP BY label")
        return {"department": by_department, "status": by_status, "risk": risk, "metrics": self.metrics()}
