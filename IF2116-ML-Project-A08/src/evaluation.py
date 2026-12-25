import numpy as np
from sklearn.metrics import confusion_matrix, average_precision_score, roc_auc_score, accuracy_score, precision_score, recall_score, f1_score
def metrics(t,p,cut):
    pred=p>=cut
    tn,fp,fn,tp=confusion_matrix(t,pred,labels=[0,1]).ravel()
    return dict(ambang=cut,AP=average_precision_score(t,p),AUC=roc_auc_score(t,p),
        akurasi=accuracy_score(t,pred),presisi=precision_score(t,pred,zero_division=0),
        recall=recall_score(t,pred,zero_division=0),F1=f1_score(t,pred,zero_division=0),TN=tn,FP=fp,FN=fn,TP=tp)

