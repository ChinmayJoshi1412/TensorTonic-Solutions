import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    res = dict()
    res["mean"]= p
    res["variance"]=p*(1-p)
    pmf = []
    for i in x:
        if i==1:
            pmf.append(p)
        else:
            pmf.append(1-p)
    res["pmf"] = pmf
    return res
    pass