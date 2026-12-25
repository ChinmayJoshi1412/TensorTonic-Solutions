import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    cdf = 0
    pmf = 0
    n_fact = math.factorial(n)
    for i in range(0,k+1):
        pmf = (n_fact/(math.factorial(i)*math.factorial(n-i)))*math.pow(p,i)*math.pow(1-p,n-i)
        cdf+=pmf
    return {"pmf":pmf,"cdf":cdf}
    pass