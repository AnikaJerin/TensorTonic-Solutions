import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    X = np.asarray(X, dtype=np.float64)
    n = len(X)

    if n == 2:
        d = X[0] - X[1]
        return d[:, None] * d[None, :] * 0.5

    X -= np.add.reduce(X, axis=0) * (1 / n)
    return np.dot(X.T, X) * (1 / (n - 1))