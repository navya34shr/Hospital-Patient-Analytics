"""Generate realistic, non-identifying demonstration patient records."""
import random
from datetime import date, timedelta
import pandas as pd

DEPARTMENTS = ['Cardiology', 'Neurology', 'Orthopedics', 'General Medicine', 'Oncology']
def generate(count=500, seed=7):
    random.seed(seed); today = date.today(); rows=[]
    for i in range(count):
        admitted = today - timedelta(days=random.randint(0, 180)); status=random.choices(['Admitted','Discharged','Critical'],[.35,.58,.07])[0]
        rows.append({'patient_code':f'HP-{2000+i}','full_name':f'Demo Patient {i+1}','age':random.randint(18,92),'gender':random.choice(['Female','Male','Other']),'department':random.choice(DEPARTMENTS),'diagnosis':'Demo diagnosis','admission_date':admitted,'discharge_date':admitted+timedelta(days=random.randint(1,12)) if status=='Discharged' else None,'status':status,'risk_score':round(random.uniform(8,98),1)})
    return pd.DataFrame(rows)
if __name__ == '__main__': generate().to_csv('../database/generated_patients.csv', index=False)
