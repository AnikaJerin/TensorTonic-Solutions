import numpy as np
# _reduce = np.add.reduce

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    X = np.asarray(X, dtype=float)
    n = len(X)

    X -= np.add.reduce(X, axis=0) * (1 / n)
    return X.T.dot(X) * (1 / (n - 1))