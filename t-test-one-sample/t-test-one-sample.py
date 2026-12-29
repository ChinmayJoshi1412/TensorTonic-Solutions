import numpy as np
import math
def t_test_one_sample(x: list, mu0: float) -> float:
    """
    Returns the t-statistic as a float.
    """
    # Write code here
    s_mean = sum(x)/len(x)
    v = 0
    for i in x:
        v+=(i-s_mean)*(i-s_mean)
    sd = math.sqrt(v/(len(x)-1))
    if sd==0:
        if s_mean==mu0:
            return 0
        elif s_mean<mu0:
            return float('-inf')
        else:
            return float('inf')
    return (s_mean-mu0)/(sd/math.sqrt(len(x)))
    pass