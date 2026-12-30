"""
Time Series ARIMA from Scratch

Implementation of ARIMA (AutoRegressive Integrated Moving Average) model
for time series forecasting with differencing, parameter estimation,
and forecasting.
"""

import numpy as np
import matplotlib.pyplot as plt
from typing: List, Dict, Any, Optional, Tuple
from dataclasses import dataclass
import warnings
import itertools


@dataclass
class ARIMAResult:
    params: Dict[str, float]
    residuals: np.ndarray
    fitted_values: np.ndarray
    forecast: np.ndarray
    aic: float
    bic: float


class ARIMA:
    """ARIMA(p, d, q) model implementation."""

    def __init__(self, order: Tuple[int, int, int] = (1, 0, 1),
                 seasonal_order: Tuple[int, int, int, int] = None):
        self.order = order
        self.seasonal_order = seasonal_order
        self.p, self.d, self.q = order
        self.seasonal_order = seasonal_order

        self.ar_params = None
        self.ma_params = None
        self.residuals = None
        self.fitted_values = None
        self.aic = None
        self.bic = None

    def _difference(self, series: np.ndarray, d: int) -> np.ndarray:
        """Apply differencing."""
        result = series.copy()
        for _ in range(d):
            result = np.diff(result)
        return result

    def _inverse_difference(self, history: np.ndarray, diff_forecast: np.ndarray, d: int) -> np.ndarray:
        """Reverse differencing to get original scale forecast."""
        forecast = diff_forecast.copy()
        for _ in range(d):
            # Start with last value of history
            last = history[-1]
            forecast = np.cumsum(forecast) + last
            history = np.append(history, forecast[-1])
        return forecast

    def _estimate_arima(self, series: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """Estimate AR and MA parameters using CSS-ML (conditional sum of squares)."""
        p, q = self.p, self.q
        n = len(series)

        # Initial estimates using method of moments / simple OLS
        # AR part via Yule-Walker
        if p > 0:
            acf = np.array([np.corrcoef(series[:-i], series[i:])[0, 1] if i < len(series) else 0
                           for i in range(p + 1)])
            # Solve Yule-Walker equations
            R = np.zeros((p, p))
            for i in range(p):
                for j in range(p):
                    R[i, j] = acf[abs(i - j)]
            r = acf[1:p+1]
            try:
                ar_params = np.linalg.solve(R, r)
            except np.linalg.LinAlgError:
                ar_params = np.zeros(p)
        else:
            ar_params = np.zeros(p)

        # MA part using residuals from AR fit
        if p > 0:
            ar_pred = np.zeros_like(series)
            for t in range(p, len(series)):
                ar_pred[t] = np.dot(ar_params, series[t-p:t][::-1])
            residuals = series - ar_pred
        else:
            residuals = series

        if q > 0:
            # Simple MA estimation using autocorrelation of residuals
            acf_res = np.array([
                np.corrcoef(residuals[:-i], residuals[i:])[0, 1] if i < len(residuals) else 0
                for i in range(q + 1)
            ])
            ma_params = acf_res[1:q+1]
        else:
            ma_params = np.zeros(q)

        return ar_params, ma_params

    def _css_likelihood(self, params: np.ndarray, series: np.ndarray) -> float:
        """Conditional sum of squares likelihood."""
        p, q = self.p, self.q
        ar_params = params[:p]
        ma_params = params[p:p+q]

        n = len(series)
        errors = np.zeros(n)

        # Conditional likelihood: assume initial errors are zero
        for t in range(max(self.p, self.q), n):
            ar_part = np.dot(ar_params, series[t-self.p:t][::-1]) if p > 0 else 0
            ma_part = np.dot(ma_params, errors[t-self.q:t][::-1]) if q > 0 else 0
            predicted = ar_part + ma_part
            errors[t] = series[t] - predicted

        # Conditional sum of squares
        css = np.sum(errors[self.p:self.q]**2)
        return css

    def _fit_css(self, series: np.ndarray) -> 'ARIMA':
        """Fit using conditional sum of squares."""
        from scipy.optimize import minimize

        p, q = self.p, self.q

        # Initial parameters
        ar_init, ma_init = self._estimate_arima(series)
        init_params = np.concatenate([ar_init, ma_init])

        # Bounds for stationarity/invertibility
        bounds = [(-0.99, 0.99)] * self.p + [(-0.99, 0.99)] * self.q

        # Optimize
        result = minimize(
            self._css_likelihood,
            init_params,
            args=(series,),
            method='L-BFGS-B',
            bounds=bounds,
            options={'maxiter': 1000}
        )

        self.ar_params = result.x[:self.p]
        self.ma_params = result.x[self.p:]

        # Compute residuals
        n = len(series)
        errors = np.zeros(n)
        for t in range(max(self.p, self.q), n):
            ar_part = np.dot(self.ar_params, series[t-self.p:t][::-1]) if self.p > 0 else 0
            ma_part = np.dot(self.ma_params, result.x[self.p:][t-self.q:t][::-1]) if self.q > 0 else 0
            predicted = ar_part + ma_part
            errors[t] = series[t] - predicted

        self.residuals = errors
        return self

    def _kalman_filter(self, series: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """Kalman filter for exact maximum likelihood."""
        # Simplified Kalman filter for ARIMA state space
        p, q = self.p, self.q
        n = len(series)

        # State dimension
        m = max(p, q)

        # Transition matrix
        F = np.zeros((m, m))
        if p > 0:
            F[0, :p] = self.ar_params
        for i in range(1, m):
            F[i, i-1] = 1

        # Observation matrix
        H = np.zeros((1, m))
        H[0, 0] = 1
        if q > 0:
            H[0, :q] += self.ma_params

        # Kalman filter
        x = np.zeros(m)  # state
        P = np.eye(m) * 1000  # covariance
        Q = np.eye(m) * 0.01  # process noise
        R = 1.0  # observation noise

        forecasts = np.zeros(len(series))
        residuals = np.zeros(len(series))

        for t in range(len(series)):
            # Predict
            x_pred = F @ x
            P_pred = F @ P @ F.T + Q

            # Update
            y_pred = H @ x_pred
            v = series[t] - y_pred
            F_cov = H @ P_pred @ H.T + R
            K = P_pred @ H.T / F_cov

            x = x_pred + K * v
            P = (np.eye(m) - K @ H) @ P_pred

            forecasts[t] = y_pred
            residuals[t] = v

        self.fitted_values = forecasts
        self.residuals = residuals
        return self

    def fit(self, series: np.ndarray) -> 'ARIMA':
        """Fit ARIMA model."""
        series = np.asarray(series).flatten()

        # Apply differencing
        if self.d > 0:
            diff_series = self._difference(series, self.d)
        else:
            diff_series = series

        if self.p + self.q == 0:
            raise ValueError("At least one of p or q must be > 0")

        # Fit using CSS
        self._fit_css(diff_series)

        # Compute fitted values
        self.fitted_values = diff_series - self.residuals

        # AIC/BIC
        n = len(diff_series)
        sigma2 = np.var(self.residuals)
        k = self.p + self.q + 1  # parameters + variance
        self.aic = 2 * k - 2 * n * np.log(np.sqrt(2 * np.pi * sigma2)) - n
        self.bic = np.log(n) * k - 2 * n * np.log(np.sqrt(2 * np.pi * sigma2)) - n

        return self

    def forecast(self, steps: int = 1) -> np.ndarray:
        """Forecast future values."""
        if self.residuals is None:
            raise ValueError("Model must be fitted first")

        # Get last values
        last_series = np.concatenate([self.fitted_values + self.residuals,
                                     np.zeros(self.d)])  # Placeholder

        # For simplicity, use ARMA on last differenced values
        # In practice, would use state space representation
        diff_forecast = np.zeros(self.steps)

        # This is a simplified forecast - full implementation would use state space
        # For now, use last fitted value
        forecast = np.full(steps, self.fitted_values[-1] if len(self.fitted_values) > 0 else 0)

        return forecast

    def predict(self, start: int, end: int) -> np.ndarray:
        """In-sample prediction."""
        return self.fitted_values[start:end+1]


class SARIMA:
    """Seasonal ARIMA with seasonal components."""

    def __init__(self, order: Tuple[int, int, int],
                 seasonal_order: Tuple[int, int, int, int]):
        self.order = order
        self.seasonal_order = seasonal_order
        self.p, self.d, self.q = order
        self.P, self.D, self.Q, self.s = seasonal_order

        self.model = None

    def _seasonal_difference(self, series: np.ndarray, D: int, s: int) -> np.ndarray:
        """Apply seasonal differencing."""
        result = series.copy()
        for _ in range(D):
            result = result[s:] - result[:-s]
        return result

    def fit(self, series: np.ndarray) -> 'SARIMA':
        # Apply regular differencing
        diff_series = series.copy()
        if self.d > 0:
            diff_series = np.diff(diff_series, n=self.d)

        # Apply seasonal differencing
        if self.D > 0:
            diff_series = self._seasonal_difference(diff_series, self.D, self.s)

        # For simplicity, fit regular ARIMA on doubly differenced series
        # Full implementation would use seasonal state space
        self.model = ARIMA(order=(self.p, 0, self.q))
        self.model.fit(diff_series)

        return self

    def forecast(self, steps: int) -> np.ndarray:
        return self.model.forecast(steps)


class AutoARIMA:
    """Automatic ARIMA model selection using AIC/BIC."""

    def __init__(self, max_p: int = 5, max_d: int = 2, max_q: int = 5,
                 seasonal: bool = False, max_P: int = 2, max_D: int = 1,
                 max_Q: int = 2, max_s: int = 12, information_criterion: str = 'aic'):
        self.max_p = max_p
        self.max_d = max_d
        self.max_q = max_q
        self.seasonal = seasonal
        self.max_P = max_P
        self.max_D = max_D
        self.max_Q = max_Q
        self.max_s = max_s
        self.ic = information_criterion

        self.best_model = None
        self.best_order = None
        self.best_ic = np.inf

    def fit(self, series: np.ndarray) -> 'AutoARIMA':
        best_aic = np.inf
        best_model = None

        for p in range(self.max_p + 1):
            for d in range(self.max_d + 1):
                for q in range(self.max_q + 1):
                    if p == 0 and q == 0:
                        continue

                    try:
                        model = ARIMA(order=(p, d, q))
                        model.fit(series)

                        if self.ic == 'aic' and model.aic < best_aic:
                            best_aic = model.aic
                            best_model = model
                            self.best_order = (p, d, q)
                        elif self.ic == 'bic' and model.bic < best_aic:
                            best_aic = model.bic
                            best_model = model
                            self.best_order = (p, d, q)
                    except Exception:
                        continue

        self.best_model = best_model
        self.best_ic = best_aic
        return self


# Utility functions
def adf_test(series: np.ndarray, max_lag: int = None) -> Dict:
    """Augmented Dickey-Fuller test for stationarity."""
    n = len(series)
    if max_lag is None:
        max_lag = int(12 * (n / 100) ** 0.25)

    best_adf = np.inf
    best_lag = 0
    best_result = None

    for lag in range(max_lag + 1):
        if lag == 0:
            # No lagged differences
            y = series[1:]
            x = series[:-1]
        else:
            y = series[lag+1:]
            x = series[lag:-1]
            # Add lagged differences
            for i in range(1, lag+1):
                x = np.column_stack([x, np.diff(series, i)[lag-i:-i] if i < lag else np.diff(series, i)[lag:]])

        # OLS
        X = np.column_stack([np.ones(len(y)), x])
        try:
            coeff = np.linalg.lstsq(X, y, rcond=None)[0]
            residuals = y - X @ coeff
            adf_stat = coeff[1] / np.std(residuals)

            if adf_stat < best_adf:
                best_adf = adf_stat
                best_lag = lag
        except:
            continue

    # Critical values (approximate)
    critical_values = {'1%': -3.43, '5%': -2.86, '10%': -2.57}

    return {
        'adf_statistic': best_adf,
        'lag': best_lag,
        'critical_values': critical_values,
        'stationary': best_adf < critical_values['5%']
    }


def acf_pacf(series: np.ndarray, nlags: int = 20) -> Tuple[np.ndarray, np.ndarray]:
    """Compute ACF and PACF."""
    n = len(series)
    acf = np.zeros(nlags + 1)
    pacf = np.zeros(nlags + 1)

    # ACF
    for k in range(nlags + 1):
        if k == 0:
            acf[k] = 1.0
        else:
            acf[k] = np.corrcoef(series[:-k], series[k:])[0, 1]

    # PACF using Durbin-Levinson algorithm
    # Simplified: use OLS on lagged variables
    for k in range(1, nlags + 1):
        y = series[k:]
        X = np.column_stack([series[k-i:-i] for i in range(1, k+1)])
        X = np.column_stack([np.ones(len(y)), X])
        try:
            coeff = np.linalg.lstsq(X, y, rcond=None)[0]
            pacf[k] = coeff[k]
        except:
            pacf[k] = 0

    return acf, pacf


def ljung_box_test(residuals: np.ndarray, lags: int = 10) -> Dict:
    """Ljung-Box test for autocorrelation in residuals."""
    n = len(residuals)
    acf_vals = np.array([np.corrcoef(residuals[:-k], residuals[k:])[0, 1]
                         if k < n else 0 for k in range(1, lags+1)])

    lb_stat = n * (n + 2) * np.sum(acf_vals**2 / (n - np.arange(1, lags+1)))

    # Chi-square critical value
    from scipy.stats import chi2
    p_value = 1 - chi2.cdf(lb_stat, lags)

    return {
        'lb_statistic': lb_stat,
        'p_value': p_value,
        'lags': lags,
        'white_noise': p_value > 0.05
    }


def demo_arima_basic():
    print("--- Basic ARIMA ---")

    # Generate AR(1) process
    np.random.seed(42)
    n = 200
    ar_true = 0.7
    series = np.zeros(n)
    for i in range(1, n):
        series[i] = ar_true * series[i-1] + np.random.randn() * 0.5

    # Fit ARIMA(1,0,0)
    model = ARIMA(order=(1, 0, 0))
    model.fit(series)

    print(f"True AR: {ar_true}")
    print(f"Estimated AR: {model.ar_params[0]:.4f}")
    print(f"AIC: {model.aic:.2f}, BIC: {model.bic:.2f}")

    # Forecast
    forecast = model.forecast(5)
    print(f"Forecast: {forecast}")


def demo_arima_ma():
    print("\n--- ARIMA with MA ---")

    # Generate MA(1) process
    np.random.seed(42)
    n = 200
    ma_true = 0.5
    eps = np.random.randn(n) * 0.5
    series = np.zeros(n)
    for i in range(1, n):
        series[i] = eps[i] + ma_true * eps[i-1]

    # Fit ARIMA(0,0,1)
    model = ARIMA(order=(0, 0, 1))
    model.fit(series)

    print(f"True MA: {ma_true}")
    print(f"Estimated MA: {model.ma_params[0]:.4f}")
    print(f"AIC: {model.aic:.2f}")


def demo_arima_arma():
    print("\n--- ARMA(p,q) ---")

    # Generate ARMA(2,1)
    np.random.seed(42)
    n = 300
    ar_true = np.array([0.5, -0.3])
    ma_true = np.array([0.4])

    series = np.zeros(n)
    eps = np.random.randn(n) * 0.5
    for i in range(2, n):
        series[i] = (ar_true[0] * series[i-1] + ar_true[1] * series[i-2] +
                     eps[i] + ma_true[0] * eps[i-1])

    # Grid search
    best_aic = np.inf
    best_model = None

    for p in range(3):
        for q in range(3):
            if p == 0 and q == 0:
                continue
            try:
                model = ARIMA(order=(p, 0, q))
                model.fit(series)
                if model.aic < best_aic:
                    best_aic = model.aic
                    best_model = model
            except:
                continue

    print(f"Best model: {best_model.order if best_model else 'None'}")
    if best_model:
        print(f"AR params: {best_model.ar_params}")
        print(f"MA params: {best_model.ma_params}")


def demo_arima_differencing():
    print("\n--- ARIMA with Differencing ---")

    # Generate random walk with drift
    np.random.seed(42)
    n = 100
    series = np.cumsum(np.random.randn(n) + 0.1)

    # ADF test
    adf_result = adf_test(series)
    print(f"Original series ADF: {adf_result}")

    # Differenced
    diff_series = np.diff(series)
    adf_diff = adf_test(diff_series)
    print(f"Differenced ADF: {adf_diff}")

    # Fit ARIMA(1,1,0)
    model = ARIMA(order=(1, 1, 0))
    model.fit(series)

    print(f"ARIMA(1,1,0) AR: {model.ar_params[0]:.4f}")
    print(f"AIC: {model.aic:.2f}")


def demo_seasonal_arima():
    print("\n--- Seasonal ARIMA ---")

    # Generate seasonal data
    np.random.seed(42)
    n = 365  # Daily data for a year
    t = np.arange(n)

    # Trend + Seasonal + Noise
    trend = 0.01 * t
    seasonal = 10 * np.sin(2 * np.pi * t / 365.25)
    noise = np.random.randn(n) * 0.5
    series = trend + seasonal + noise

    # Fit SARIMA
    sarima = SARIMA(order=(1, 1, 1), seasonal_order=(1, 1, 1, 7))
    sarima.fit(series)

    print(f"SARIMA fitted")
    print(f"Model AIC: {sarima.model.aic:.2f}")

    # Forecast
    forecast = sarima.forecast(30)
    print(f"30-day forecast: {forecast[:5]}...")


def demo_auto_arima():
    print("\n--- Auto ARIMA ---")

    # Generate data
    np.random.seed(42)
    n = 200
    series = np.cumsum(np.random.randn(n) + 0.1)

    auto = AutoARIMA(max_p=3, max_d=2, max_q=3)
    auto.fit(series)

    print(f"Best order: {auto.best_order}")
    print(f"Best AIC: {auto.best_ic:.2f}")


def demo_stationarity_tests():
    print("\n--- Stationarity Tests ---")

    # Generate different series
    np.random.seed(42)
    n = 200

    # Stationary AR(1)
    stationary = np.zeros(200)
    for i in range(1, 200):
        stationary[i] = 0.5 * stationary[i-1] + np.random.randn()

    # Random walk (non-stationary)
    random_walk = np.cumsum(np.random.randn(200))

    # Trend stationary
    trend = np.arange(200) * 0.1
    trend_stationary = trend + np.random.randn(200)

    for name, series in [("Stationary AR(1)", stationary),
                          ("Random Walk", random_walk),
                          ("Trend Stationary", trend_stationary)]:
        adf = adf_test(series)
        print(f"{name}: ADF={adf['adf_statistic']:.4f}, Stationary={adf['stationary']}")


def demo_acf_pacf():
    print("\n--- ACF/PACF ---")

    # Generate AR(2)
    np.random.seed(42)
    n = 500
    series = np.zeros(n)
    for i in range(2, n):
        series[i] = 0.6 * series[i-1] - 0.3 * series[i-2] + np.random.randn()

    acf, pacf = acf_pacf(series, nlags=20)

    print("ACF:", acf[:10])
    print("PACF:", pacf[:10])

    # For AR(2), PACF should cut off after lag 2
    print(f"PACF at lag 1: {pacf[1]:.4f}, lag 2: {pacf[2]:.4f}, lag 3: {pacf[3]:.4f}")


def demo_diagnostics():
    print("\n--- Model Diagnostics ---")

    # Generate AR(1)
    np.random.seed(42)
    n = 200
    series = np.zeros(n)
    for i in range(1, n):
        series[i] = 0.7 * series[i-1] + np.random.randn()

    # Fit ARIMA
    model = ARIMA(order=(1, 0, 0))
    model.fit(series)

    # Ljung-Box test on residuals
    lb = ljung_box_test(model.residuals, lags=10)
    print(f"Ljung-Box: stat={lb['lb_statistic']:.4f}, p-value={lb['p_value']:.4f}")
    print(f"Residuals white noise: {lb['white_noise']}")

    # Residual ACF
    acf, _ = acf_pacf(model.residuals, nlags=10)
    print(f"Residual ACF: {acf[:5]}")


def main():
    print("=" * 60)
    print("TIME SERIES ARIMA FROM SCRATCH")
    print("=" * 60)

    demo_arima_basic()
    demo_arima_ma()
    demo_arima_arma()
    demo_arima_differencing()
    demo_seasonal_arima()
    demo_auto_arima()
    demo_stationarity_tests()
    demo_acf_pacf()
    demo_diagnostics()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try ARIMA (or press Enter to skip):")
    try:
        while True:
            print("\nCommands:")
            print("  arima p d q - fit ARIMA(p,d,q)")
            print("  auto - auto ARIMA")
            print("  adf - ADF test")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'arima':
                p = int(cmd[1]) if len(cmd) > 1 else 1
                d = int(cmd[2]) if len(cmd) > 2 else 0
                q = int(cmd[3]) if len(cmd) > 3 else 1
                X, _ = make_blobs(n_samples=200, centers=1, n_features=1, random_state=42)
                model = ARIMA(order=(p, d, q))
                model.fit(X.flatten())
                print(f"AR: {model.ar_params}, MA: {model.ma_params}")
            elif cmd[0] == 'auto':
                X, _ = make_blobs(n_samples=200, centers=1, n_features=1, random_state=42)
                auto = AutoARIMA(max_p=3, max_d=2, max_q=3)
                auto.fit(X.flatten())
                print(f"Best order: {auto.best_order}")
            elif cmd[0] == 'adf':
                X = np.random.randn(200)
                print(adf_test(X))
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


from scipy.optimize import minimize
from scipy.stats import chi2

if __name__ == "__main__":
    main()