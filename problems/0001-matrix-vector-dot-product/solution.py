def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    import numpy as np
    result=[]
    for row in a:
        if len(row)!=len(b):
            return -1
        d=np.dot(row,b)
        result.append(d)
    return result