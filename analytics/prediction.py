"""Baseline readmission-risk classifier; requires labelled historical data."""
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
def train(df):
    features=['age','gender','department','risk_score']; target='readmitted_30d'
    pre=ColumnTransformer([('cat',OneHotEncoder(handle_unknown='ignore'),['gender','department'])],remainder='passthrough')
    return Pipeline([('preprocess',pre),('model',RandomForestClassifier(n_estimators=200,random_state=7,class_weight='balanced'))]).fit(df[features],df[target])
