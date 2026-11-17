# Literature review and source audit

Access audit: **18 November 2026**. This document separates source claims, independently checked implementation facts, and questions for the experiments. Numerical paper claims below are not results produced by this repository.

## Source identity, access and rights

| Source | Version actually inspected | Access and limits |
|---|---|---|
| **A: Kelly, Malamud and Zhou, The Virtue of Complexity in Return Prediction** | Journal of Finance 79(1), February 2024, pp. 459–503; DOI 10.1111/jofi.13298. Full 45-page article obtained from the Yale economics mirror. The NBER w30217 PDF, July 2022/revised October 2022, was also obtained; its 116 pages include a working-paper Internet Appendix. | [Publisher article](https://onlinelibrary.wiley.com/doi/full/10.1111/jofi.13298), [Yale full text](https://economics.yale.edu/sites/default/files/2024-01/The%20Journal%20of%20Finance%20-%202023%20-%20KELLY%20-%20The%20Virtue%20of%20Complexity%20in%20Return%20Prediction%20%281%29.pdf), [NBER PDF](https://www.nber.org/system/files/working_papers/w30217/w30217.pdf). Article states CC BY-NC-ND. Paper PDFs and extracted text remain ignored local research inputs, outside the repository's own software license. |
| **A supporting material** | Publisher page explicitly links Internet Appendix and Replication Code. Direct supplement downloads returned HTTP 403. An apparent mirror of the replication archive was downloaded for inspection; its provenance is not authenticated against the blocked publisher archive. | [Publisher supplement page](https://onlinelibrary.wiley.com/doi/full/10.1111/jofi.13298#support-information-section), [apparent mirror](https://github.com/Explorer-cc/jofi13298-sup-0002-replicationcode). No standalone software license found in the mirror. No code is copied into the implementation. The older NBER appendix must not be described as the verified final journal appendix. |
| **B: Guo, Huang, Li and Yu, (Mis)Understanding Benign Overfitting in Equity Return Prediction** | arXiv:2608.23761 v1, 2026; full HTML and primary author repository inspected by the source-audit agent. | [arXiv HTML](https://arxiv.org/html/2608.23761v1), [author code](https://github.com/Jiawei98/BenignOverfitting). See [paper_b_notes.md](paper_b_notes.md) for the detailed source and license audit. |
| **C: Buncic, Simplified: A Closer Look at the Virtue of Complexity in Return Prediction** | The supplied Aalto URL's indexed version identifies 1 August 2025. That URL now returns HTTP 404. Author homepage links a March 2026 SSRN revision; SSRN metadata says 116 pages, last revised 25 March 2026, but full PDF downloads returned HTTP 403. The author's **full slide deck dated 22 October 2025** was obtained and read, together with accessible indexed extracts of the August 2025 paper. | [Supplied PDF URL](https://gsf.projectsites.aalto.fi/wp-content/uploads/sites/10/2025/09/kmz.pdf), [SSRN record](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5239006), [author page](https://www.danielbuncic.com/), [author-linked full slides](https://drive.google.com/file/d/15GmTFjuDxVF23B6ETVAGmZmgOeNVx78P/view). **Full-paper review is incomplete.** The slides support the core methodological comparison; they do not establish that every revision, proof or appendix of the March 2026 paper has been reviewed. SSRN record states all rights reserved/no reuse without permission. Slides and source extracts are not redistributed. |

The user explicitly permits progress on feasible independent components when a paper cannot be accessed. Completing C's full-paper audit requires obtaining a lawful accessible copy from SSRN or the author, recording its SHA-256/version, and checking its revised simulation, appendix, hyperparameter grids and linked data against these notes. No unavailable table is reconstructed from a chart.

## A: what the complexity claim means

The conceptual target is a fixed conditional expectation, \(R_{t+1}=f(G_t)+\epsilon_{t+1}\), where the raw information set \(G_t\) does not expand as the fitted dimension grows. A rich nonlinear transformation \(S_t\) changes the approximation to \(f\), while the fitted output remains a high-dimensional linear regression. A fixed-weight, one-hidden-layer random-feature network is therefore directly relevant; equivalence to an arbitrary neural network trained end to end does not follow (A pp. 460–461).

A's correctly specified analysis varies both the dimensionality of the DGP and of its fitted model. Its more relevant misspecified analysis holds a full DGP fixed, observes a subset of its signals and increases the observed fraction \(q\). These are distinct comparative statics. A's Theorem 1 gives increasing, concave optimal forecast and timing performance in the latter setting **under its assumptions**, including sufficiently mixed spectra and negligible aggregate observed–unobserved cross-block covariance, \(\mathrm{tr}(\Psi_{12}\Psi_{21})=o(P)\) (pp. 481–486). It is not a theorem that arbitrary feature additions improve every financial prediction task.

The theory assumes independent time-indexed signal vectors with specified zero first/third moments and bounded fourth moments; a bounded covariance operator with a limiting spectrum; independent homoskedastic innovations with finite fourth moment; and a rotationally symmetric random coefficient vector with finite limiting signal norm (Assumptions 1–5, pp. 465–467, 481). These restrictions matter for trace reductions and random-matrix limits. Empirical persistent predictors and changing markets cannot simply be declared to satisfy them. A normalizes the unconditional untimed asset mean and Sharpe to zero in the theory (p. 469), while explicitly recognizing that the observed U.S. market has a positive mean (p. 491).

At \(P\approx T\), weakly regularized covariance inversion amplifies noise. Beyond interpolation, the minimum-norm solution can have smaller forecast variance even though training error is zero. A also finds that nontrivial ridge shrinkage can improve performance, and that MSE and Sharpe need not select the same penalty under misspecification (pp. 470–480). A's \(10^{-3}\) curve is a small positive ridge penalty, **not exact zero-penalty interpolation**. The recovery of risk after the interpolation peak does not by itself prove asymptotically vanishing excess risk.

## A: empirical protocol that can be implemented

The application is **one aggregate U.S. market return time series and market timing**, not stock-level cross-sectional alpha. The paper identifies the monthly CRSP value-weighted market excess return and 1926–2020 raw sample (p. 487). The data vintage, precise return field and inflation dating must be matched to the actual downloaded source rather than inferred from a field name.

The 15 inputs in footnote 33 are the following 14 Goyal–Welch variables plus the last observed market excess return. Definitions below describe the intended construction; source-specific units and dating must be confirmed by the data loader. Rescaling all values of one raw variable by a constant is canceled by its later standard deviation scaling, but changing a return definition or log transformation is not.

| Input | Construction/meaning |
|---|---|
| `dp` | \(\log(D12/P)\), dividend–price ratio |
| `dy` | \(\log(D12/P_{t-1})\), dividend yield |
| `ep` | \(\log(E12/P)\), earnings–price ratio |
| `de` | \(\log(D12/E12)=dp-ep\), dividend payout ratio |
| `svar` | Sum of squared daily market returns in the month |
| `bm` / `b/m` | Book-to-market ratio |
| `ntis` | Net equity expansion |
| `tbl` | Treasury bill rate |
| `lty` | Long-term government bond yield |
| `ltr` | Long-term government bond return |
| `tms` | \(lty-tbl\), term yield spread |
| `dfy` | \(BAA-AAA\), corporate default yield spread |
| `dfr` | Corporate bond return minus long-term government bond return |
| `infl` | Inflation, with availability convention explicitly recorded |
| lagged market excess return | Return known at the forecast origin, predicting the next month's excess return |

A's inflation footnote regards its underlying month-end price information as available at time \(t\), although the official statistic is usually released in \(t+1\). A strict release-date robustness run should lag or exclude inflation. C's October 2025 slides Appendix A-1 uses lagged inflation, and the inspected third-party reproduction also notes a timing difference. These conventions must not be silently conflated.

At each date, raw predictors are divided by their expanding historical **sample standard deviations** without subtracting their means. At least 36 initial months are required. Returns are divided by the root mean square of the **previous** 12 returns, excluding the current target. The target is consequently volatility-standardized rather than the original simple excess return. A full economic evaluation must distinguish this standardized exposure from raw capital returns. Before each fit, RFF columns are divided by their training-window sample standard deviations and the same divisors are applied to the test point; the original regressions are not centered (pp. 487–489 and mirror `volstdbwd.m`, `tryrff_v2_function_for_each_sim.m`).

The hidden weights are fixed within a realization: \(\omega_i\sim N(0,I_{15})\), and features are paired \(\sin(2\omega_i'G_t),\cos(2\omega_i'G_t)\). The paper's equation (20) does not include a \(\sqrt{2/P}\) factor. The subsequent per-column standardization cancels a common positive feature scale, but numerical penalty conventions must still be declared. Larger models use the same underlying random directions as smaller ones; draw a maximal set once per seed (p. 488).

With design \(X\in\mathbb R^{T\times P}\), A uses

\[
\hat\beta_z=(X'X/T+zI)^{-1}X'y/T,
\qquad \min_\beta\;T^{-1}\|y-X\beta\|^2+z\|\beta\|^2.
\]

Thus the unnormalized normal-equation penalty is \(\lambda=Tz\). The rolling windows are \(T\in\{12,60,120\}\); principal bandwidth is 2; \(z\in\{10^{-3},10^{-2},\ldots,10^3\}\); maximum fitted dimension is 12,000; and paper curves use **1,000** independent feature realizations (pp. 488–489). A smaller draw count is a methodological reproduction with Monte Carlo limitations.

For forecast origin \(t\), training pairs end at \((G_{t-1},R_t)\), and \(G_t\) predicts \(R_{t+1}\). Timing return is \(\hat f_t R_{t+1}\) on the standardized-return scale. Curves average each realization's complete-sample metrics; Table I instead evaluates an averaged forecast/strategy. Code inspection confirms both operations. Annualized empirical Sharpe uses centered standard deviation and \(\sqrt{12}\). A's empirical \(R^2\) is \(1-\mathrm{Var}(R-\hat f)/\mathrm{Var}(R)\) (footnote 40); it is neither the usual historical-average-relative SSE score nor necessarily a zero-forecast MSE score.

The mirror contains a consequential bookkeeping detail: its nominal candidate list includes odd counts, but `floor(Plist/2)` random directions generate twice that many columns. An independently implemented paired-feature grid should use even counts and record the actual fitted dimension. For an exact mirror comparison, preserve both nominal and actual values. The nominal list is defined by the MATLAB colon-expression in `tryrff_v2_function_for_each_sim.m`; it has finer spacing around \(T\), not every integer from 2 through 12,000.

## B: benign fitting, shrinkage and the historical average

B distinguishes a decline in ridgeless prediction error after interpolation from benign overfitting in the strict sense of fitting noise while approaching the Bayes prediction risk. Its prediction-error criterion includes irreducible noise; convergence to noise variance and superiority to an appropriately estimated mean are separate statements. It compares ridgeless fitting with optimally regularized ridge, and describes why strong ridge can suppress the fitted signal component until forecasts approach the training historical average. Its empirical null is no incremental predictive slopes, \(\beta=0\), rather than zero unconditional expected market return. These theoretical comparisons rely on explicit DGP and spectral assumptions (B Sections 2–4; detailed notes in [paper_b_notes.md](paper_b_notes.md)).

B uses training-window centering of both response and features, then restores the response mean, giving an **unpenalized intercept**. It reports forecast-averaged results over 100 independent RF draws, including \(z=0,10^3,10^9\) and sequential validation-selected penalties. Nominal \(P/T\) alone misses the complexity of a strongly shrunken model; with normalized singular values \(d_j\), total ridge EDF is \(1+\sum_j d_j^2/(d_j^2+z)\). The intercept adds one, and the zero-penalty limit is bounded by design rank; \(P+1\) is not valid when centered features exceed \(T-1\).

B's reported lack of incremental prediction is a source conclusion to test. It does not imply that nonlinear structure cannot exist in other markets or DGPs. The finite sample, volatility transformation, benchmark horizon and tuning protocol all constrain the interpretation.

## C: intercept, aggregation and what is currently verified

C's available paper extracts (August 2025 pp. 9, 15, 20; full text blocked) and the **author's full October 2025 slides 6–9 and 24–28** identify two changes: allow an unpenalized intercept and evaluate performance after aggregating forecasts. The centering operation is local to each training sample; demeaning the entire OOS forecast series with future information would be a different and inadmissible trading protocol. A's option `demean=1` already supports training centering and restoring the response mean, but the published baseline sets it to zero.

For seed \(s\), define \(q_{t,s}=\hat f_{t,s}R_{t+1}\). The quantities

\[
S^{-1}\sum_s\mathrm{SR}(q_{\cdot,s})
\quad\text{and}\quad
\mathrm{SR}\!\left(S^{-1}\sum_s q_{\cdot,s}\right)
\]

answer different questions: performance of a randomly drawn fitted algorithm versus performance of the deployable ensemble. Sharpe is nonlinear, so equality is not expected. The second strategy is implementable by netting the component weights; calculating the first metric does not itself require actually executing many gross positions. C's stronger language about infeasibility/cost is therefore an interpretation, not a mathematical consequence of averaging per-seed Sharpe. A fair comparison must report both estimands and the same aggregation for every candidate.

C reports that allowing the mean and changing aggregation makes simple ridge and historical-average models competitive and removes the particular monotone pattern that favors A's largest configuration. C's October slides show these comparisons but cannot substitute for review of all March 2026 revisions. No numerical claims from its unavailable tables are adopted as independently established here. The original paper's theory does not become false merely because this empirical comparison changes; its scope and its empirical interpretation must be assessed separately.

## Questions for the independent study

The experiments should distinguish: (i) recovery after the interpolation peak; (ii) genuinely small excess risk under a known synthetic DGP; (iii) regularization reducing EDF while nominal dimension rises; and (iv) incremental economic performance over equally specified chronological benchmarks. Essential paired ablations are intercept/centering, penalty scaling, feature count, volatility normalization, historical-average horizon, aggregation and momentum/volatility exposure. Random-feature seed variability is computational uncertainty, not additional independent financial observations. Conditional findings and failed replications must remain visible.

## Source-use caution

The source PDFs, slides, mirror archive and extracted text in `artifacts/sources/` are local audit material only. This review paraphrases methodological facts and adds independent critique; it does not reproduce their figures. The inspected article's equation (21) prints a linear term in its cosine expansion; the correct mathematical expansion is \(\cos u=1-u^2/2+O(u^4)\). Derivations in this project use the correct identity and do not inherit that apparent typographical error. No review here is an independent proof verification of every random-matrix appendix argument.
