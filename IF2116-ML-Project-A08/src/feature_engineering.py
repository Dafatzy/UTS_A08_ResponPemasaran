import numpy as np
def engineer(frame):
    return frame.assign(log_saldo=np.sign(frame.balance)*np.log1p(frame.balance.abs()),
                        pernah=(frame.pdays>=0).astype(int),jeda=frame.pdays.clip(lower=0)).drop(columns=['balance','pdays'])

