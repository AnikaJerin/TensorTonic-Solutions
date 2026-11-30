import numpy as np
from math import sqrt

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    n = len(x)
    mean = float(sum(x)/n)
    variance = sum((i-mean)**2 for i in x)/(n-1)

    return {'variance': float(variance),
           'standard_deviation': sqrt(variance)}