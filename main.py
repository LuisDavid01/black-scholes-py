# this is my Black scholes Model

import numpy as np
from scipy.stats import norm
import sys

args = sys.argv



def black_scholes(stock_price,strike_price,interest_rate,time_to_maturity,volatility):
    d1 = (np.log(stock_price / strike_price) + (interest_rate + volatility ** 2 / 2) * time_to_maturity) / (volatility * np.sqrt(time_to_maturity))
    d2 = d1 - volatility * np.sqrt(time_to_maturity)
    norm_d1 = norm.cdf(d1)
    norm_d2 = norm.cdf(d2)
    call = stock_price * norm_d1 - strike_price * np.exp(-interest_rate * time_to_maturity) * norm_d2
    
    #put option differs norm distribution
    norm_minus_d1 = norm.cdf(-d1)
    norm_minus_d2 = norm.cdf(-d2)
    put = np.exp(-interest_rate * time_to_maturity) * strike_price * norm_minus_d2 - stock_price * norm_minus_d1
    return (call, put)
try:
    s = int(args[1])
    k = int(args[2])
    r = float(args[3])
    t = float(args[4])
    v = float(args[5])
    print(f"stock price: {s=}, strike price: {k=}, interest rate: {r=}, time to maturity: {t=}, volatility: {v=}")
except:
    print("Error: Invalid arguments")
    sys.exit(0)
call, put = black_scholes(s,k,r,t,v)
print(f"call price: {call}, put price: {put}")
