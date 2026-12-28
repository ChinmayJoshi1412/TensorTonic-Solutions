import math

def poisson_pmf_cdf(lam: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    def pmf(lam,k):
        res = math.pow(lam,k)/(math.factorial(k)*math.exp(lam))
        return res
    res = dict()
    res["pmf"] = pmf(lam,k)
    cdf = 0
    for i in range(k+1):
        cdf+=pmf(lam,i)
    res["cdf"] = cdf
    return res
    pass