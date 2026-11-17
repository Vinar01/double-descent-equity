"""Paired time-series evaluation; random-feature seeds are not market samples."""
import numpy as np
import statsmodels.api as sm


def sharpe(r):
    r = np.asarray(r, float)
    sd = r.std(ddof=1)
    return float(np.sqrt(12)*r.mean()/sd) if sd > 0 else float("nan")


def strategy(forecast, realized_raw, sigma, cost_bps=0.0, practical=False):
    """Paper gross f*r/sigma; practical exposure clipped f/(3*sigma).

    In practical mode f predicts r/sigma. Mean-variance risk aversion=3
    implies raw asset weight f/(3*sigma), clipped to [-1,2]. Starting
    portfolio is cash, and its first purchase is charged turnover.
    """
    f, r, s = np.asarray(forecast), np.asarray(realized_raw), np.asarray(sigma)
    w = np.clip(f/(3*s), -1, 2) if practical else f/s
    turnover = np.abs(np.diff(w, prepend=0))
    gross = w*r
    net = gross-turnover*cost_bps/10000
    return w, gross, net, turnover


def metrics(y, f, benchmark):
    y, f, benchmark = map(np.asarray, [y,f,benchmark])
    e = y-f
    corr = np.corrcoef(y,f)[0,1] if np.std(f)>1e-15 else np.nan
    return {"mse":float(np.mean(e**2)), "r2_ha":float(1-np.sum(e**2)/np.sum((y-benchmark)**2)),
            "r2_zero":float(1-np.sum(e**2)/np.sum(y**2)),
            "r2_paper_variance":float(1-np.var(e)/np.var(y)),
            "forecast_bias":float(np.mean(f-y)), "forecast_variance":float(np.var(f)),
            "forecast_corr":float(corr)}


def block_indices(n, block, rng):
    if n < 2 or block < 1 or block > n:
        raise ValueError("Invalid block length")
    starts = rng.integers(0,n-block+1, size=int(np.ceil(n/block)))
    return (starts[:,None]+np.arange(block)).ravel()[:n]


def paired_bootstrap(y, f, benchmark, repetitions=499, block=12, seed=1701):
    """Moving-block CI for loss improvement; positive favors model.

    Descriptive marginal intervals; no exchangeability or discovery claim.
    """
    y, f, benchmark = map(np.asarray,[y,f,benchmark])
    delta = (y-benchmark)**2-(y-f)**2
    rng = np.random.default_rng(seed)
    draws = [delta[block_indices(len(y), min(block,len(y)),rng)].mean() for _ in range(repetitions)]
    return {"loss_improvement":float(delta.mean()), "loss_ci_low":float(np.quantile(draws,.025)),
            "loss_ci_high":float(np.quantile(draws,.975)), "block":block, "bootstrap_reps":repetitions}


def hac_alpha(returns, benchmarks, lags=4):
    X = sm.add_constant(np.asarray(benchmarks), has_constant="add")
    r = sm.OLS(np.asarray(returns),X).fit(cov_type="HAC",cov_kwds={"maxlags":lags})
    # A benchmark regressed on itself has exactly zero unexplained return.
    # Roundoff residuals must not become a spurious significant alpha.
    if np.max(np.abs(r.resid)) < 1e-12*max(1.0,float(np.std(returns))):
        return {"alpha_annual":0.0,"alpha_t_hac":float("nan"),"alpha_ci_low":0.0,"alpha_ci_high":0.0}
    ci = r.conf_int()[0]*12
    return {"alpha_annual":float(12*r.params[0]), "alpha_t_hac":float(r.tvalues[0]),
            "alpha_ci_low":float(ci[0]), "alpha_ci_high":float(ci[1])}


def economic_metrics(gross, net, turnover):
    net = np.asarray(net)
    wealth = np.cumprod(1+net)
    # Excess-only wealth is a diagnostic; not total funded wealth.
    peak = np.maximum.accumulate(np.r_[1,wealth])[1:]
    return {"gross_sharpe":sharpe(gross), "net_sharpe":sharpe(net),
            "annual_mean_excess":float(12*net.mean()), "annual_vol":float(np.sqrt(12)*net.std(ddof=1)),
            "max_drawdown_excess_only":float(np.min(wealth/peak-1)),
            "monthly_turnover":float(np.mean(turnover)), "annual_cost_drag":float(12*np.mean(np.asarray(gross)-net))}
