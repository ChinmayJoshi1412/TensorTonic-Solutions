import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    product=0
    for i in range(0,len(x)):
        product+=x[i]*y[i]
    return product