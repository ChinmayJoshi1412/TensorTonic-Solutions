import numpy as np
import math

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    norm_1 = 0
    for i in range(0,len(a)):
        norm_1+= a[i]*a[i]
    norm_2 = 0
    for i in range(0,len(b)):
        norm_2+= b[i]*b[i]
    if math.sqrt(norm_1)==0 or math.sqrt(norm_2)==0:
        return 0
    else:
        dot_product = 0
        for i in range(0,len(a)):
            dot_product+=a[i]*b[i]
        return dot_product/(math.sqrt(norm_1)*math.sqrt(norm_2))
    pass