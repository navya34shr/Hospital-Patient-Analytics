"""Load a validated CSV into MySQL using pandas."""
import sys, pandas as pd
from config import Config
from analytics.data_cleaning import clean
from models.patient import PatientRepository
def import_csv(path):
    df=clean(pd.read_csv(path)); repository=PatientRepository(Config.__dict__)
    for _, row in df.iterrows(): repository.create(row.fillna('').to_dict())
    return len(df)
if __name__=='__main__': print(f'Imported {import_csv(sys.argv[1])} records')
