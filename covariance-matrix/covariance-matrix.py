import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    X = np.array(X, dtype=np.float64)
    N = X.shape[0]

    X -= X.mean(axis=0)
    cov = X.T @ X
    cov /= N - 1

    return cov