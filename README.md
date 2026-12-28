# Black-Scholes Options Pricer and SPY Volatility Skew

A Python tool that prices European options, calculates their Greeks, and backs out implied volatility from market prices. I built it to understand how option prices turn into volatility, and to measure the skew in real SPY options.

![SPY implied volatility skew](spy_skew.png)

## What it does

- Prices calls and puts with Black-Scholes
- Calculates delta, gamma, vega and theta
- Solves for implied volatility using Newton-Raphson
- Plots implied volatility by strike for SPY options about one month from expiry

## What the chart shows

If Black-Scholes held exactly, implied volatility would be the same at every strike and the line would be flat. Instead, it slopes down.

Markets tend to crash down, not up. Investors buy index puts to protect their portfolios, and in a crash the stocks in an index fall together, so that protection matters most when it is needed. The dealers selling those puts are left short gamma in a falling market, so they charge extra. That is the skew.

## Checks

- Prices satisfy put-call parity
- Prices are also checked away from the money. Parity alone missed a bracket error in d1, because it holds for any value of d1
- Pricing an option and then solving for its implied volatility returns the original volatility, for calls and puts
- Delta matches the change in price from a small move in the stock

## Limitations

- The model assumes European options and no dividends. SPY options are American and SPY pays quarterly dividends
- Yahoo Finance quotes are unofficial and can be stale, so the chart uses bid-ask midpoints and drops options with no bid
- The interest rate is typed in by hand
- Puts and calls may not meet exactly at the money, because of the interest rate used and quotes not being taken at the same moment as the SPY price

## How to run it

```
pip install -r requirements.txt
python options_pricer.py
python skew.py
```

`options_pricer.py` prints a worked example. `skew.py` downloads current SPY options, then shows and saves the chart.
