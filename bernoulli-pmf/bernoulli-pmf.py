import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    # x = np.asarray(x)
    q = 1.0 - p

    return{'pmf':np.where(x,p,q),
          'mean':p,
          'variance':p*(1-p)}