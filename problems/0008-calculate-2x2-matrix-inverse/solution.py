import numpy as np
def inverse_2x2(matrix: list[list[float]]) -> list[list[float]] | None:
    dt=np.linalg.det(matrix)
    if(dt!=0):
        return np.linalg.inv(matrix)
    else:
        return None