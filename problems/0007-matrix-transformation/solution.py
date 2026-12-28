import numpy as np

def transform_matrix(A: list[list[int|float]], T: list[list[int|float]], S: list[list[int|float]]) -> list[list[int|float]]:
    A=np.array(A)
    T=np.array(T)
    S=np.array(S)
    t=[]
    if(np.linalg.det(T)!=0 and np.linalg.det(S)!=0):
        t=np.linalg.inv(T)
    else:
        return -1
    if(t.shape[1]==A.shape[0] and A.shape[1]==S.shape[0]):
        trans_Mat=np.dot(np.dot(t,A),S)
    else:
        return -1
    return trans_Mat.tolist()