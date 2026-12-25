import numpy as np
import math

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    res = dict()
    mean = sum(x)/len(x)
    total = 0
    for i in x:
        total+=(i-mean)*(i-mean)
    v = total/(len(x)-1)
    sd = math.sqrt(v)
    res["variance"]=v
    res["standard_deviation"] = sd
    return res
    pass