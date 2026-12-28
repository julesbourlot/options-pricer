import numpy as np
import yfinance as yf
import matplotlib.pyplot as plt
from datetime import datetime
from options_pricer import implied_vol

r = 0.0428 #1 Month US-Treasury Yield as of 12/05/2026
spy = yf.Ticker("SPY")
S = spy.history(period="5d")["Close"].iloc[-1]


today = datetime.now()
expiry = min(spy.options, key=lambda d: abs((datetime.strptime(d, "%Y-%m-%d") - today).days - 30))
T = (datetime.strptime(expiry, "%Y-%m-%d") - today).days / 365
chain = spy.option_chain(expiry)
print(S, expiry, T)

def get_ivs(table, kind):
    strikes, ivs = [], []
    for _, row in table.iterrows():
        K = row["strike"]

        if K < 0.80*S or K > 1.10*S:
            continue

        if kind == "put" and K > S:
            continue
        
        if kind == "call" and K < S:
            continue

        if row["bid"] == 0:
            continue
    
        mid = (row["ask"]+row["bid"])/2
    
        iv = implied_vol(mid, S, K, T, r, tol=1e-6, guess=0.20, max_try=100, kind=kind)
        if iv is not None and 0 < iv < 2:
            strikes.append(K)
            ivs.append(iv * 100)
    return strikes, ivs


put_k, put_iv = get_ivs(chain.puts, "put")
call_k, call_iv = get_ivs(chain.calls, "call")


plt.figure(figsize=(10,6))
plt.plot(put_k,put_iv,label = "OTM Puts")
plt.plot(call_k, call_iv, label = "OTM Calls")
plt.axvline(x=S, color='red', linestyle='--', linewidth=1.5, label='SPY Price')
plt.xlabel("Strike Price ($)")
plt.ylabel("Implied Volatility (%)")
plt.title(f"SPY implied volatility skew, expiry {expiry}")
plt.legend()
plt.savefig("spy_skew.png", dpi=150)
plt.show()  




