import numpy as np

def transform_basis(B: list[list[int]], C: list[list[int]]) -> list[list[float]]:
    mat_b = np.array(B, dtype=float)
    mat_c = np.array(C, dtype=float)
    c_inv = np.linalg.inv(mat_c)
    P = c_inv @ mat_b
    return P.tolist()
