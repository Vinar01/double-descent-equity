"""Goyal monthly workbook parser; dates always name the target month."""
from pathlib import Path
import numpy as np
import pandas as pd

PREDICTORS = ["dfy", "infl", "svar", "de", "lty", "tms", "tbl", "dfr",
              "dp", "dy", "ltr", "ep", "bm", "ntis", "lag_return"]


def load_goyal(path, inflation_lag=1, end="2020-12-31"):
    if not isinstance(inflation_lag, int) or isinstance(inflation_lag, bool) or inflation_lag < 0:
        raise ValueError("inflation_lag must be a nonnegative integer")
    raw = pd.read_excel(path, sheet_name="Monthly")
    required = {"yyyymm", "Index", "D12", "E12", "b/m", "tbl", "AAA", "BAA",
                "lty", "ntis", "Rfree", "infl", "ltr", "corpr", "svar", "CRSP_SPvw"}
    if required - set(raw):
        raise ValueError(f"Missing workbook fields: {required-set(raw)}")
    date = pd.to_datetime(raw.yyyymm.astype(str), format="%Y%m") + pd.offsets.MonthEnd(0)
    raw.index = date
    if raw.index.duplicated().any() or not raw.index.is_monotonic_increasing:
        raise ValueError("Dates must be unique and ordered")
    if not raw.yyyymm.diff().dropna().isin([1,89]).all():
        raise ValueError("Nonconsecutive monthly workbook")
    ret = raw.CRSP_SPvw - raw.Rfree
    G = pd.DataFrame(index=date)
    G["dfy"] = raw.BAA-raw.AAA
    G["infl"] = raw.infl.shift(inflation_lag)
    G["svar"] = raw.svar
    G["de"] = np.log(raw.D12)-np.log(raw.E12)
    G["lty"], G["tms"], G["tbl"] = raw.lty, raw.lty-raw.tbl, raw.tbl
    G["dfr"] = raw.corpr-raw.ltr
    G["dp"] = np.log(raw.D12)-np.log(raw.Index)
    G["dy"] = np.log(raw.D12)-np.log(raw.Index.shift(1))
    G["ltr"] = raw.ltr
    G["ep"] = np.log(raw.E12)-np.log(raw.Index)
    G["bm"], G["ntis"], G["lag_return"] = raw["b/m"], raw.ntis, ret
    # Start 1927 and require 36 observed months for each expanding std.
    G = G.loc["1927-01-01":]
    G = G / G.expanding(min_periods=36).std(ddof=1)
    # Return in month u is scaled using months u-12,...,u-1 only.
    sigma = np.sqrt(ret.pow(2).rolling(12, min_periods=12).mean()).shift(1)
    frame = G.shift(1).copy()  # row u contains G_(u-1), never G_u
    frame["target"] = ret/sigma
    frame["raw_return"] = ret
    frame["sigma"] = sigma
    frame["feature_date"] = pd.Series(date.to_numpy(), index=date).shift(1)
    frame = frame.loc[:end].replace([np.inf, -np.inf], np.nan).dropna()
    if not len(frame) or not (frame.feature_date < frame.index).all():
        raise ValueError("Invalid forecast alignment")
    gaps = frame.index.to_period("M").astype(int).to_series().diff().dropna()
    if not gaps.eq(1).all():
        raise ValueError("Missing months after complete-case filtering; inspect raw data")
    return frame


def training_indices(t, window, mode="rolling"):
    if mode not in {"rolling", "expanding", "fixed"}:
        raise ValueError(mode)
    if t < window:
        raise ValueError("Insufficient training data")
    if mode == "fixed":
        return np.arange(window)
    return np.arange(max(0,t-window) if mode == "rolling" else 0,t)
