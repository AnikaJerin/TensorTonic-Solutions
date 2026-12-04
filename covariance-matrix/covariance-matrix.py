import numpy as np
_reduce = np.add.reduce

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    X = np.asarray(X, dtype=float, order='F')
    n = len(X)

    X -= np.add.reduce(X) * (1 / n)
    return X.T.dot(X) * (1 / (n - 1))