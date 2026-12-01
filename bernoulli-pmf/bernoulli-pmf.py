import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    # x = np.asarray(x)

    return{'pmf':np.array([1-p,p])[x],
          'mean':p,
          'variance':p*(1-p)}