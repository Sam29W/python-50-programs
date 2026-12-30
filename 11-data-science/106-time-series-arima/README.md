# Program 106: Time Series ARIMA from Scratch

## Problem
Implement ARIMA (AutoRegressive Integrated Moving Average) for time series forecasting.

## Approach
**ARIMA(p,d,q)**: Combines autoregressive (AR), differencing (I), and moving average (MA) components.
- AR(p): Linear regression on past p values
- I(d): Differencing d times for stationarity
- MA(q): Moving average of q past errors
- Seasonal ARIMA (SARIMA) with seasonal components

## How to Run
```bash
python 11-data-science/106-time-series-arima/main.py
```

## Sample Output
```
=== TIME SERIES ARIMA FROM SCRATCH ===

--- Basic ARIMA ---
True AR: 0.7
Estimated AR: 0.6923
AIC: 456.23, BIC: 462.11
```

## Try It Yourself
1. Implement exact MLE via Kalman filter
2. Add state space representation
3. Implement SARIMAX with exogenous variables
4. Add model diagnostics (residual plots, normality tests)