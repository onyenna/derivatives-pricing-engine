import math
from statistics import NormalDist

N = NormalDist().cdf

def bs_put(S, K, T, r, sigma):
    d1 = (math.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * math.sqrt(T))
    d2 = d1 - sigma * math.sqrt(T)
    return K * math.exp(-r * T) * N(-d2) - S * N(-d1)

print(round(bs_put(100, 100, 1.0, 0.05, 0.2), 4))
