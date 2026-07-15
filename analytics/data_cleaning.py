import pandas as pd
REQUIRED = ['patient_code','full_name','age','gender','department','diagnosis','admission_date','status','risk_score']
def clean(df):
    missing=set(REQUIRED)-set(df.columns)
    if missing: raise ValueError(f'Missing columns: {sorted(missing)}')
    df=df.copy().drop_duplicates('patient_code').dropna(subset=['full_name','department'])
    df['age']=pd.to_numeric(df['age'],errors='coerce').clip(0,120)
    df['risk_score']=pd.to_numeric(df['risk_score'],errors='coerce').clip(0,100)
    for c in ['admission_date','discharge_date']: df[c]=pd.to_datetime(df.get(c),errors='coerce').dt.date
    return df.dropna(subset=['age','risk_score'])
