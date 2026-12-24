import pandas as pd
from pathlib import Path
from hashlib import sha256
from sklearn.model_selection import StratifiedGroupKFold
def load(path):
    path=Path(path)
    if sha256(path.read_bytes()).hexdigest()!="d1513ec63b385506f7cfce9f2c5caa9fe99e7ba4e8c3fa264b3aaf0f849ed32d":
        raise ValueError("Versi CSV berbeda dari M1")
    return pd.read_csv(path,sep=";")
def split(x,y):
    profile=x.drop(columns=["pdays","previous"]).assign(pernah=x.pdays.ge(0))
    g=profile.groupby(list(profile),dropna=False,sort=False).ngroup()
    tr,te=next(StratifiedGroupKFold(5,shuffle=True,random_state=42).split(x,y,g))
    assert set(g.iloc[tr]).isdisjoint(g.iloc[te])
    return tr,te
