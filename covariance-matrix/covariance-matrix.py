import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    X = np.asarray(X, dtype=np.float64)
    n = len(X)

    X -= X.sum(axis=0) * (1.0 / n)
    return (X.T @ X) * (1.0 / (n - 1))