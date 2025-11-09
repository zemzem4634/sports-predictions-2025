import os, joblib, numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

def features_from_football(df: pd.DataFrame):
    df = df.copy().dropna(subset=['FTHG','FTAG'])
    df['goal_diff'] = df['FTHG'] - df['FTAG']
    X = df[['goal_diff']].values
    y = df['FTR'].map({'H':1,'D':0,'A':0}).fillna(0).astype(int).values
    return X,y

def train_and_save(df, path='model.joblib'):
    X,y = features_from_football(df)
    if len(X) < 30:
        raise ValueError('not enough data')
    X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)
    clf = LogisticRegression(max_iter=1000)
    clf.fit(X_train,y_train)
    joblib.dump(clf, path)
    return clf

def load_model(path='model.joblib'):
    if not os.path.exists(path):
        return None
    return joblib.load(path)

def predict_from_input(model, recent_goal_diff: float):
    x = np.array([[recent_goal_diff]])
    try:
        p = model.predict_proba(x)[0][1]
    except Exception:
        p = float(model.predict(x)[0])
    return float(p)
