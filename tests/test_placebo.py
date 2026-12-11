"""Donor chronology contracts and optional audit of retained placebo artifacts."""
import importlib.util
import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("placebo_under_test", ROOT/"scripts"/"run_placebo.py")
PLACEBO = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PLACEBO)


def test_donor_is_contiguous_and_strictly_older_than_training_for_all_seeds():
    window = 12
    targets = np.arange(25, 700, dtype=int)
    paths = []
    for seed in range(101, 121):
        starts = PLACEBO.donor_starts(targets, window, seed)
        assert (starts >= 0).all()
        assert (starts+window < targets-window).all()
        assert starts[0] == 0
        # This checks the strict boundary: equality is forbidden.
        assert (starts <= targets-2*window-1).all()
        np.testing.assert_array_equal(starts[:71], PLACEBO.donor_starts(targets[:71], window, seed))
        paths.append(starts)
    assert len({tuple(path) for path in paths}) == 20


def test_no_donor_exists_at_the_exclusion_boundary():
    with pytest.raises(ValueError):
        PLACEBO.donor_starts(np.array([24]), 12, 1)
    with pytest.raises(ValueError):
        PLACEBO.donor_starts(np.array([25.5]), 12, 1)
    with pytest.raises(ValueError):
        PLACEBO.donor_starts(np.array([25]), True, 1)
    assert PLACEBO.self_tests()["status"] == "passed"


def test_retained_draws_have_identical_dates_and_correct_null_quantiles():
    path = ROOT/"artifacts"/"placebo"
    required = ("manifest.json", "draw_metrics.csv", "donor_paths.csv.gz", "null_quantiles.csv")
    if not all((path/name).exists() for name in required):
        pytest.skip("The retained-artifact audit requires the complete local placebo bundle")
    config = json.loads((path/"manifest.json").read_text())["config"]
    # Literal CSV 'null' is part of the schema, not a missing value.
    draws = pd.read_csv(path/"draw_metrics.csv", keep_default_na=False)
    donor = pd.read_csv(path/"donor_paths.csv.gz", keep_default_na=False)
    quantiles = pd.read_csv(path/"null_quantiles.csv", keep_default_na=False)
    assert len(draws) == (len(config["null_seeds"])+1)*len(config["intercepts"])*2
    assert set(draws.kind) == {"observed", "null"}
    assert draws.n.eq(492).all()
    assert donor.groupby("draw").size().eq(492).all()
    assert (donor.donor_next_index < donor.response_train_first_index).all()
    assert (donor.donor_train_last_index+1 == donor.donor_next_index).all()
    assert (donor.donor_next < donor.response_train_first).all()
    assert (donor.donor_next_feature_date < donor.response_train_first).all()
    assert sorted(draws.loc[draws.kind=="null", "null_seed"].unique()) == config["null_seeds"]
    for row in quantiles.itertuples(index=False):
        subset = draws[(draws.intercept==row.intercept)&(draws.penalty==row.penalty)]
        null = subset.loc[subset.kind=="null", row.metric].to_numpy()
        expected = np.quantile(null, [.05, .5, .95])
        np.testing.assert_allclose([row.null_q05, row.null_q50, row.null_q95], expected, atol=1e-13)
        assert row.observed == pytest.approx(subset.loc[subset.kind=="observed", row.metric].iloc[0])


def test_retained_observed_counterpart_matches_main_experiment():
    path = ROOT/"artifacts"
    if not ((path/"placebo"/"forecasts.csv.gz").exists() and (path/"historical_medium"/"forecasts.csv.gz").exists()):
        pytest.skip("Main and placebo local forecast paths are unavailable")
    placebo = pd.read_csv(path/"placebo"/"forecasts.csv.gz", keep_default_na=False)
    placebo = placebo[placebo.kind=="observed"]
    main = pd.read_csv(path/"historical_medium"/"forecasts.csv.gz", dtype={"penalty":str})
    main = main[(main.model=="rff")&(main.window==12)&(main.p==240)&(main.date>="1980-01-01")
                &main.penalty.isin(["1000", "cv"])].copy()
    main["penalty"] = main.penalty.replace({"1000":"fixed"})
    merged = placebo.merge(main, left_on=["date", "rf_seed", "intercept", "penalty"],
        right_on=["date", "seed", "intercept", "penalty"], suffixes=("_placebo", "_main"), validate="one_to_one")
    assert len(merged) == len(placebo) == 5904
    # Main forecast CSV uses 12 significant digits; placebo retains full floats.
    np.testing.assert_allclose(merged.forecast_placebo, merged.forecast_main, rtol=1e-10, atol=1e-10)
    np.testing.assert_allclose(merged.y_placebo, merged.y_main, rtol=1e-10, atol=1e-10)
    np.testing.assert_allclose(merged.ha_placebo, merged.ha_main, rtol=1e-10, atol=1e-10)
