import numpy as np
from dd_equity.evaluation import hac_alpha

def test_spanned_return_does_not_create_roundoff_significance():
    rng=np.random.default_rng(8)
    market=rng.normal(size=120)
    managed=rng.normal(size=120)
    result=hac_alpha(managed,np.column_stack([market,managed]))
    assert result['alpha_annual']==0
    assert np.isnan(result['alpha_t_hac'])
    assert result['alpha_ci_low']==result['alpha_ci_high']==0
