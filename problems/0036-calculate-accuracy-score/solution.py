import numpy as np

def accuracy_score(y_true, y_pred):
    x=len(y_true)
    y=0
    for t,p in zip(y_true,y_pred):
        if t==p:
            y+=1
    ans=y/x
    return ans