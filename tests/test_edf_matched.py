import importlib.util
from pathlib import Path
import numpy as np
import pytest
from dd_equity.numerics import fit_ridge

spec=importlib.util.spec_from_file_location('edf',Path(__file__).parents[1]/'scripts/run_edf_matched.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)

@pytest.mark.parametrize('intercept',[False,True])
def test_edf_matching_uses_only_design(intercept):
    rng=np.random.default_rng(19);X=rng.normal(size=(12,60));y=rng.normal(size=12)
    for target in [1.5,3,6,9]:
        lam=module.penalty_for_edf(X,target,intercept)
        fit=fit_ridge(X,y,lam,intercept)
        assert fit.edf==pytest.approx(target,abs=1e-10)
        assert module.penalty_for_edf(X,target,intercept)==lam
