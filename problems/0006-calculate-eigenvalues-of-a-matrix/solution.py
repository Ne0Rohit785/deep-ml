def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    import numpy as np
    eigenval=np.linalg.eigvals(matrix)
    eigenval=np.real(eigenval)
    return np.sort(eigenval)[::-1]