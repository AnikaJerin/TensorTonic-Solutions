import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    A = np.array(A)
    R, C = A.shape

    result = np.empty((C,R), dtype=A.dtype)

    for i in range (R):
        result[:,i] = A[i,:]
    return result
