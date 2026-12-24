"""Jalankan dari folder proyek. Hanya muat joblib dari sumber tepercaya."""
import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, pandas as pd, joblib,json
from src.data_preprocessing import load,split
from src.feature_selection import select
from src.feature_engineering import engineer
from src.models import final_pipeline
from src.evaluation import metrics
from src.visualization import matrix
from threadpoolctl import threadpool_limits
import matplotlib
matplotlib.use('Agg')
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
raw=load('data/raw/bank-full.csv')
x=select(raw)
assert engineer(x).shape==(45211,12)
y=raw.y.eq("yes").astype(int)
tr,te=split(x,y)
ref=pd.read_csv('results/evaluation/prediksi.csv')
np.testing.assert_array_equal(te,ref.baris)
pack=joblib.load('models/final_model/A08.joblib')
cut=pack['threshold']
assert cut==json.load(open('models/model_config.json'))['threshold']
with threadpool_limits(1):
    p=pack['model'].predict_proba(x.iloc[te])[:,1]
    q=final_pipeline().fit(x.iloc[tr],y.iloc[tr]).predict_proba(x.iloc[te])[:,1]
np.testing.assert_allclose(p,q,rtol=0,atol=1e-12)
np.testing.assert_allclose(p,ref.skor,rtol=0,atol=1e-12)
m=metrics(y.iloc[te],p,cut)
for k,v in m.items():
    np.testing.assert_allclose(v,pd.read_csv('results/tables/uji.csv').iloc[-1][k])
matrix(y.iloc[te],p,cut).figure_.savefig('results/figures/06_matriks.png',bbox_inches='tight')
print('Lulus. Prediksi tersimpan dan pelatihan ulang cocok.',pd.Series(m))
