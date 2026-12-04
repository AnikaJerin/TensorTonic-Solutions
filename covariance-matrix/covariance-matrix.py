import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    X = np.asarray(X, dtype=np.float64)
    X -= X.mean(axis=0)
    return X.T.dot(X) / (X.shape[0] - 1)