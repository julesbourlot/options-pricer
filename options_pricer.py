import numpy as np
from scipy.stats import norm

def d1_d2(S, K, T, r, sigma):
    d1 = ((np.log(S/K))+((r+((sigma**2)/2))*T))/(sigma*np.sqrt(T))
    d2 = d1 - (sigma*(np.sqrt(T)))
    return d1, d2

def call_price(S, K, T, r, sigma):
    d1, d2 = d1_d2(S, K, T, r, sigma)
    call = (S*norm.cdf(d1))-((K*np.exp(-r*T))*norm.cdf(d2))
    
    return call

def put_price(S, K, T, r, sigma):
    d1, d2 = d1_d2(S, K, T, r, sigma)
    put = ((K*np.exp(-r*T))*norm.cdf(-d2))-(S*norm.cdf(-d1))
    
    return put


def vega(S, K, T, r, sigma):
    d1, d2 = d1_d2(S, K, T, r, sigma)
    vega = S*norm.pdf(d1)*np.sqrt(T)
    
    return vega

def implied_vol(market_price, S, K, T, r, tol=1e-6, guess=0.20, max_try=100, kind="call"):
    sigma = guess
    for i in range(max_try):
        if kind == "call":
            price = call_price(S, K, T, r, sigma)
        else:
            price = put_price(S, K, T, r, sigma)
        diff = price - market_price
        if abs(diff) < tol:
                
            return sigma
        
        v = vega(S, K, T, r, sigma)
        if v < 1e-8:
            return None
        sigma = sigma - diff / v
        
    return None
        

def delta(S, K, T, r, sigma):
    d1, d2 = d1_d2(S, K, T, r, sigma)
    call_delta = norm.cdf(d1) 
    put_delta = norm.cdf(d1) - 1
    
    return call_delta, put_delta

def gamma(S, K, T, r, sigma):
    d1, d2 = d1_d2(S, K, T, r, sigma)
    gamma = (norm.pdf(d1))/(S * sigma * np.sqrt(T))
    
    return gamma

def theta(S, K, T, r, sigma):
    d1, d2 = d1_d2(S, K, T, r, sigma)
    decay = (-S * norm.pdf(d1) * sigma)/(2 * np.sqrt(T))
    interest = r * K * np.exp(-r*T)
    theta_call = (decay - (interest*norm.cdf(d2)))/365
    theta_put = (decay + (interest*norm.cdf(-d2)))/365
    

    return theta_call, theta_put




if __name__ == "__main__":
    S, K, T, r, sigma = 107, 100, 1, 0.05, 0.2824
    market_price = 13.85
    c = call_price(S, K, T, r, sigma)
    p = put_price(S, K, T, r, sigma)
    iv = implied_vol(market_price, S, K, T, r, guess=0.50)
    call_Delta, put_Delta = delta(S, K, T, r, sigma)
    Gamma = gamma(S, K, T, r, sigma)
    call_Theta, put_Theta = theta(S, K, T, r, sigma)
    Vega = vega(S, K, T, r, sigma)

    results = {
        "Call Price":c,
        "Put Price":p,
        "Implied Vol": iv,
        "Call Delta": call_Delta,
        "Put Delta": put_Delta,
        "Gamma":Gamma,
        "Vega":Vega,
        "Call Theta": call_Theta,
        "Put Theta": put_Theta,

    }

    for name, value in results.items():
        print(f"{name}:{value:.4f}")


