import numpy as np
from sklearn.compose import make_column_transformer, make_column_selector
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import make_pipeline
from sklearn.ensemble import HistGradientBoostingClassifier
def model(est):
    prep=make_column_transformer((StandardScaler(),make_column_selector(dtype_include=np.number)),
          (OneHotEncoder(handle_unknown='ignore',sparse_output=False),make_column_selector(dtype_include='object')))
    return make_pipeline(prep,est)

def final_pipeline():
    return model(HistGradientBoostingClassifier(max_iter=80,max_leaf_nodes=15,learning_rate=.05,early_stopping=False,random_state=42))
