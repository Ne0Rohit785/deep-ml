def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    import numpy as np
    x=0 if mode=='column' else 1
    means=np.mean(matrix,axis=x)
    return means