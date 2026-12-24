from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    res = {}
    mean = sum(x)/len(x)
    sorted_x = sorted(x)
    median = mean
    if len(x)%2==0:
        median = (sorted_x[(len(x)-1)//2] + sorted_x[((len(x)-1)//2) + 1])/2
    else:
        median = sorted_x[(len(x))//2]
    occur = dict()
    mode = x[0]
    max_occur = 1
    for i in x:
        if i in occur:
            occur[i] = occur[i] + 1
        else:
            occur[i] = 1
        if occur[i]>max_occur:
            mode = i
            max_occur = occur[i]
        elif occur[i]==max_occur:
            mode = i if i<mode else mode
    res["mean"]=mean
    res["median"]=median
    res["mode"]=mode
    return res
    pass