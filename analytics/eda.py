import pandas as pd
def summary(df):
    return {'patients':len(df),'average_age':round(df.age.mean(),1),'average_risk':round(df.risk_score.mean(),1),'by_department':df.department.value_counts().to_dict(),'by_status':df.status.value_counts().to_dict()}
