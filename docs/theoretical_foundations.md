# Mathematical foundations and limits of the claims

This document derives the estimators and risk identities used in the project. Algebraic identities, distribution-specific results, and interpretations of financial evidence are separated explicitly. No historical performance result is inferred from a theorem. Throughout, $n=N$ is the number of training observations and $p=P$ is the number of fitted slope features; an optional intercept is counted separately.

## A. What bias–variance decomposition actually says

Let an independent test observation satisfy $Y_0=f_*(x)+\varepsilon_0$, conditional on $X_0=x$, with $\mathbb E[\varepsilon_0\mid X_0=x]=0$, $\mathbb E[\varepsilon_0^2\mid X_0=x]=\sigma^2(x)<\infty$. Let $D$ denote the random training sample and $U$ any additional algorithm randomness. Assume the test noise is conditionally independent of $(D,U)$. Write $m(x)=\mathbb E_{D,U}[\hat f_{D,U}(x)]$. Adding and subtracting $m(x)$ gives

\[
Y_0-\hat f(x)=\varepsilon_0+[f_*(x)-m(x)]+[m(x)-\hat f(x)].
\]

All cross terms have zero expectation under the stated conditioning. Therefore

\[
\mathbb E[(Y_0-\hat f(x))^2\mid X_0=x]
=\underbrace{[m(x)-f_*(x)]^2}_{\text{squared bias}}
+\underbrace{\mathbb E_{D,U}[(\hat f(x)-m(x))^2]}_{\text{variance}}
+\underbrace{\sigma^2(x)}_{\text{test noise}}.
\]

Integrating over an independent test covariate yields population prediction risk. Independence of predictors within one observation is unnecessary for this identity. Finite second moments and the relevant zero cross terms are necessary. With a fixed training design, averaging only over its response noise gives a *different conditional decomposition* from averaging over new training designs and random features. A Monte Carlo estimate must state which randomness it averages.

The classical U-shaped curve is an interpretation: richer nested models often reduce approximation bias while unstable fitting increases variance. The identity itself asserts neither monotonicity nor a U shape. Variance can decrease after interpolation. Bias–variance decomposition continues to hold when that happens. In time series, the independent-test formulation must be replaced by a forecasting filtration or a justified dependence assumption; it cannot silently treat the next return as independent of training information.

## B. Least squares, row space, null space, and minimum norm

Consider $y=X\beta_*+\varepsilon$, $X\in\mathbb R^{n\times p}$. Start without an intercept. Let the compact singular value decomposition be $X=U_r S_r V_r^\top$, where $r=\operatorname{rank}(X)$ and $S_r=\operatorname{diag}(s_1,\ldots,s_r)$ has positive entries. Then

\[
X^\dagger=V_rS_r^{-1}U_r^\top,\qquad
\hat\beta_0=X^\dagger y,\qquad
X\hat\beta_0=U_rU_r^\top y.
\]

This is the least-squares fit for every rank. It interpolates precisely when $y\in\operatorname{col}(X)$. The condition $p>n$ alone does not guarantee interpolation: duplicate or constant columns may leave $r<n$.

For full column rank with $p<n$, the normal equation gives the unique estimator

\[
\hat\beta_{\mathrm{OLS}}=(X^\top X)^{-1}X^\top y.
\]

For full row rank with $p>n$, $XX^\top$ is invertible and

\[
\boxed{\hat\beta_0=X^\top(XX^\top)^{-1}y.}
\]

Here is a proof of the minimum-norm property. The row space $\operatorname{row}(X)=\operatorname{col}(X^\top)$ and null space $\ker(X)$ are orthogonal complements in $\mathbb R^p$. The displayed solution lies in the row space and satisfies $X\hat\beta_0=y$. Every other interpolant has the form $\hat\beta_0+v$, $v\in\ker(X)$. Consequently

\[
\|\hat\beta_0+v\|^2=\|\hat\beta_0\|^2+\|v\|^2\geq\|\hat\beta_0\|^2,
\]

with equality only at $v=0$. The same orthogonal argument proves minimum norm among all least-squares solutions when interpolation is impossible. Alternatively, the Lagrangian of $\min_b\frac12\|b\|^2$ subject to $Xb=y$ gives $b=X^\top a$, $XX^\top a=y$.

The identifiable noiseless component is $\Pi_X\beta_*$, where $\Pi_X=X^\dagger X=V_rV_r^\top$. Training data cannot distinguish $\beta_*$ from $\beta_*+v$ for $v\in\ker(X)$. That does not mean predictions on fresh covariates are identical: their difference is $x_0^\top v$, with mean square $v^\top\Sigma v$, $\Sigma=\mathbb E[x_0x_0^\top]$. Parameter error and prediction error therefore use different geometries.

If $\mathbb E[\varepsilon\mid X]=0$, $\operatorname{Cov}(\varepsilon\mid X)=\sigma^2 I_n$, and the test covariate is independent with second-moment matrix $\Sigma$, then the *conditional excess prediction risk* is exactly

\[
\begin{split}
\mathbb E_\varepsilon[(\hat\beta_0-\beta_*)^\top\Sigma(\hat\beta_0-\beta_*)\mid X]
={}&\beta_*^\top(I-\Pi_X)\Sigma(I-\Pi_X)\beta_*\\
&+\sigma^2\operatorname{tr}\{\Sigma X^\dagger(X^\dagger)^\top\}.
\end{split}
\]

The cross term vanishes after averaging over training noise. It need not vanish in one realization. Under heteroskedastic or correlated training noise, replace $\sigma^2 I_n$ inside the trace by its conditional covariance matrix. Add the irreducible test-noise variance to obtain total prediction MSE in the correctly specified independent-test model.

Small positive singular values amplify noise through $1/s_j$. The matrix condition number should state whether it refers to $X$, its nonzero singular spectrum, or a regularized Gram matrix. A singular $p\times p$ covariance for $p>n$ has infinite ordinary condition number even if its nonzero spectrum is well behaved.

## C. An exact example of the interpolation peak

Assume i.i.d. training rows $x_i\sim N(0,I_p)$, a deterministic coefficient with $\|\beta_*\|^2=\tau^2$, independent mean-zero homoskedastic noise of variance $\sigma^2>0$, no fitted intercept, and a fresh $x_0\sim N(0,I_p)$. Gaussian noise is unnecessary for the following expectation; Gaussian design is essential to this finite-sample calculation.

For $p<n-1$, OLS is unbiased conditional on $X$, so

\[
\mathbb E R_{\mathrm{excess}}=\sigma^2\mathbb E\operatorname{tr}(X^\top X)^{-1}
=\boxed{\sigma^2\frac{p}{n-p-1}}.
\]

For $p>n+1$, rotational symmetry gives $\mathbb E\Pi_X=(n/p)I_p$. Since $I-\Pi_X$ is a projection, its expected squared projection of $\beta_*$ is $\tau^2(1-n/p)$. The noise term is $\sigma^2\operatorname{tr}(XX^\top)^{-1}$. Hence

\[
\boxed{\mathbb E R_{\mathrm{excess}}=\tau^2\left(1-\frac np\right)+\sigma^2\frac{n}{p-n-1}.}
\]

One can establish the inverse-moment step directly. For an $m\times d$ i.i.d. Gaussian matrix $Z$, $m\geq d$, partition its columns into $z_j$ and $Z_{-j}$. The Schur complement implies

\[
[(Z^\top Z)^{-1}]_{jj}
=\{z_j^\top[I-Z_{-j}(Z_{-j}^\top Z_{-j})^{-1}Z_{-j}^\top]z_j\}^{-1}.
\]

Conditional on $Z_{-j}$, the denominator has a $\chi^2_{m-d+1}$ distribution: it is squared Gaussian length in a subspace of that dimension. Integration of its density yields $\mathbb E[(\chi^2_\nu)^{-1}]=1/(\nu-2)$ when $\nu>2$, and infinity otherwise. Thus $\mathbb E\operatorname{tr}(Z^\top Z)^{-1}=d/(m-d-1)$ when finite. Apply this with $Z=X$ or $Z=X^\top$.

**Moment caveat.** With nonzero noise, expected risk is infinite at $p=n-1,n,n+1$. The fitted coefficients and realized test error are still finite almost surely for the square full-rank case. A finite Monte Carlo average near the threshold is not evidence of a finite population mean, and averaging more seeds need not stabilize it. Report quantiles and finite realized losses; do not compare an infinite theoretical expectation with a finite simulation as if they were equal.

Let $p/n\to\gamma\ne1$. The finite expressions yield

\[
R_{\mathrm{excess}}(\gamma)=
\begin{cases}
\sigma^2\gamma/(1-\gamma),&\gamma<1,\\
\tau^2(1-1/\gamma)+\sigma^2/(\gamma-1),&\gamma>1.
\end{cases}
\]

These proportional-limit formulas also arise under wider moment assumptions; the exact finite-sample Gaussian formulas above are our own derivation of a special case. [Hastie, Montanari, Rosset and Tibshirani](https://www.stat.berkeley.edu/~ryantibs/papers/ridgeless.pdf) study broader designs and explicitly distinguish conditional risk from total prediction error.

The noise component falls after interpolation because a greater number of available directions can absorb fitting noise. The null-space signal bias increases in this isotropic example. Indeed, for $\gamma>1$,

\[
\frac{dR_{\mathrm{excess}}}{d\gamma}
=\frac{\tau^2}{\gamma^2}-\frac{\sigma^2}{(\gamma-1)^2}.
\]

It is negative immediately after the peak, but need not stay negative. When $\tau^2>\sigma^2$, there is a minimum at $\gamma=\tau/(\tau-\sigma)$, followed by an increase toward the null risk $\tau^2$. If signal and noise are fixed, total MSE adds $\sigma^2$.

Two interpretation limits are crucial. First, this correctly specified family has increasing risk for $\gamma<1$; an initial classical descent requires decreasing approximation error, for example omitted predictive variables or a growing nonlinear dictionary. Changing $p$ while regenerating a normalized $\beta_*$ defines a family of DGPs rather than a single nested-model experiment. Second, with fixed nonzero isotropic signal and $p/n\to\infty$, excess risk approaches $\tau^2$, not zero. A second descent alone is not risk consistency or evidence of financial predictability. In general, the interpolation threshold is a rank phenomenon, not a universal vertical line at nominal $P/N=1$.

## D. Ridge, normalization, intercepts, and stable computation

The project convention is

\[
\min_{a,b}\ \frac1n\|y-a\mathbf1-Xb\|^2+\lambda\|b\|^2,\qquad\lambda\geq0.
\]

The intercept $a$ is unpenalized when enabled. Define training means $\bar x,\bar y$, $C=I_n-\mathbf1\mathbf1^\top/n$, $X_c=CX$, $y_c=Cy$. Differentiating in $a$ gives $\hat a=\bar y-\bar x^\top\hat b$. Differentiating the resulting centered objective gives

\[
(X_c^\top X_c+n\lambda I_p)\hat b=X_c^\top y_c,
\quad
\boxed{\hat b_\lambda=(X_c^\top X_c+n\lambda I_p)^{-1}X_c^\top y_c}
\]

for $\lambda>0$. Without an intercept, use $X,y$ directly. A convention with the unnormalized sum of squares instead uses $\alpha=n\lambda$. Thus a published grid called “lambda” is not transferable until its objective and feature scaling are checked.

The SVD of the design used in fitting gives

\[
\hat b_\lambda=V_r\operatorname{diag}\left(\frac{s_j}{s_j^2+n\lambda}\right)U_r^\top y_c.
\]

Compared with least squares, the fitted coefficient in direction $j$ is multiplied by $s_j^2/(s_j^2+n\lambda)$. Small singular directions shrink most. Ridge introduces bias but limits noise amplification. The coefficient filter is bounded by $1/(2\sqrt{n\lambda})$. For fixed finite data, as $\lambda\downarrow0$, ridge converges to $X_c^\dagger y_c$, including when the design is rank deficient. This is a mathematical limit; a numerical pseudoinverse with a positive tolerance truncates tiny singular values and defines a related estimator that must be logged.

The dual identity is

\[
\hat b_\lambda=X_c^\top(X_cX_c^\top+n\lambda I_n)^{-1}y_c.
\]

To verify it, multiply the right side by $X_c^\top X_c+n\lambda I_p$, use $(X_c^\top X_c+n\lambda I_p)X_c^\top=X_c^\top(X_cX_c^\top+n\lambda I_n)$, and obtain $X_c^\top y_c$. Uniqueness for $\lambda>0$ completes the argument. Use Cholesky or symmetric solves for positive ridge and an SVD for zero ridge; the inverse notation states an identity, not an instruction to form inverses.

For fixed data and $\lambda\to\infty$, slopes vanish. Forecasts converge to the training mean with an unpenalized intercept and to zero without one. This gives a direct explanation for high-dimensional ridge approximating a historical-average forecast; it does not require a complicated predictive mechanism. The historical average must use the same expanding or rolling sample for an exact comparison. Penalizing the intercept changes this limiting benchmark.

Training demeaning followed by adding the training mean back is algebraically equivalent to an unpenalized intercept. Demeaning the final OOS forecast series using its full-sample mean uses future information and is a different operation. For nonlinear features, center the *constructed feature matrix* to obtain intercept equivalence: centering raw inputs before applying a sine or cosine does not generally reproduce the same transformed design.

Global rescaling also matters. Replacing $X$ by $cX$, while representing the same predictions with coefficient $b/c$, makes ridge's equivalent penalty $\lambda/c^2$ in the original parameterization. Ridgeless predictions are invariant to a common nonzero feature scaling; ridge predictions at a fixed numeric penalty are not. Rescaling individual coordinates can change the minimum-norm solution because it changes which norm is minimized.

## E. Nominal dimension and effective degrees of freedom

For fixed design and fixed $\lambda>0$, ridge is a linear smoother in $y$. With an intercept,

\[
\hat y=H_\lambda y,\qquad
H_\lambda=J+X_c(X_c^\top X_c+n\lambda I_p)^{-1}X_c^\top,
\quad J=\mathbf1\mathbf1^\top/n.
\]

Since $JX_c=0$, the intercept contributes one orthogonal direction. Cyclicity of trace and the SVD give

\[
\boxed{\mathrm{EDF}=\operatorname{tr}(H_\lambda)
=1+\sum_{j=1}^{r}\frac{s_j^2}{s_j^2+n\lambda}.}
\]

Without an intercept omit the one and use the uncentered singular values. Equivalently, if $d_j=s_j^2/n$ are sample covariance eigenvalues, slope EDF is $\sum_j d_j/(d_j+\lambda)$. Its derivative in $\lambda$ is negative for every positive singular value. The endpoints are $r+1$ and $1$ with an intercept, or $r$ and $0$ without it. Since $r\leq n-1$ for centered data, total EDF never exceeds $n$.

As an arithmetic illustration, if all relevant $d_j/\lambda\leq10^{-4}$ and $r\leq119$, slope EDF is at most $119\times10^{-4}=0.0119$. A nominal 12,000-feature model then has total EDF at most 1.0119 with an intercept. This is a conditional bound, not an observed project measurement.

EDF measures sensitivity of fitted values to responses for a fixed design and tuning rule. If $\lambda$, bandwidth, feature seed, or architecture is selected using those responses, $\operatorname{tr}(H_{\hat\lambda})$ omits selection complexity. It is also not a complete description of extrapolation or robustness. At ridgeless interpolation EDF equals $n$ regardless of how much $p$ exceeds $n$, so EDF alone does not explain second descent.

## F. Generalization and a qualified benign-overfitting statement

Empirical risk is $\hat R(f)=n^{-1}\sum_i(y_i-f(x_i))^2$. Population risk is $R(f)=\mathbb E[(Y-f(X))^2]$ under a specified evaluation distribution. Interpolation means $\hat R=0$; generalization concerns the population quantity. A change in that distribution can invalidate a training-distribution risk guarantee.

Capacity depends on the estimator and its geometry. For example, for the class $\{x\mapsto b^\top x:\|b\|\leq B\}$, its empirical Rademacher complexity is

\[
\frac Bn\mathbb E_\eta\left\|\sum_i\eta_i x_i\right\|
\leq\frac Bn\sqrt{\sum_i\|x_i\|^2},
\]

where the $\eta_i$ are independent random signs. Under i.i.d. mean-zero design, its expectation is at most $B\sqrt{\operatorname{tr}(\Sigma)/n}$. Turning this into a bounded squared-loss generalization bound additionally needs bounded predictions and outcomes, or suitable tail assumptions and a different concentration argument. No distribution-free conclusion follows by substituting $p=12{,}000$ into a heuristic formula.

For minimum norm, the exact bias/noise identity in Section B is often more informative. “Benign overfitting” here means noisy interpolation together with small excess prediction risk; *risk-consistent benign overfitting* is the stronger asymptotic statement that this excess risk tends to zero. An excess-risk reduction after interpolation establishes neither definition by itself without a reference scale and assumptions.

For a covariance with eigenvalues $\mu_1\geq\mu_2\geq\cdots\geq0$, define

\[
r_k=\frac{\sum_{j>k}\mu_j}{\mu_{k+1}},\qquad
R_k=\frac{(\sum_{j>k}\mu_j)^2}{\sum_{j>k}\mu_j^2},\qquad
k_* =\min\{k:r_k\geq bn\}.
\]

A useful sufficient regime, after normalizing $\|\Sigma_n\|=1$ and bounding signal norms/noise scales, has $r_0/n\to0$, $k_*/n\to0$, and $n/R_{k_*}\to0$. The first controls a sufficient bias bound; the last two control noise. A representative bound is

\[
R_{\mathrm{excess}}\lesssim
\|\beta_*\|^2\|\Sigma\|
\max\left\{\sqrt{r_0/n},r_0/n,\sqrt{\log(1/\delta)/n}\right\}
+\sigma_y^2\log(1/\delta)\left(k_*/n+n/R_{k_*}\right).
\]

This statement is specialized: it uses i.i.d. mean-zero observations, independent sub-Gaussian coordinates in the covariance eigenbasis, conditionally sub-Gaussian mean-zero noise, and a full-spanning design condition, with constants and sample-size restrictions. For fixed confidence the displayed sufficient terms vanish in the stated regime; shrinking failure probability requires its logarithmic factors to vanish as well. These are sufficient conditions, not a universal necessary-and-sufficient characterization. See Definition 1 and Theorem 4 in the [Bartlett–Long–Lugosi–Tsigler preprint](https://arxiv.org/html/1906.11300v2) (the published version numbers the main result differently).

The mechanism is a small signal-bearing head and a sufficiently broad tail of directions with low predictive importance. Interpolation can spread noise across that tail, while the head retains signal. A sharp eigenvalue cutoff or rapid decay can leave too few tail directions and amplify noise. Eigenvalue decay alone is insufficient: signal alignment and scale also matter through the bias term. Signal in a low-variance direction can be expensive to recover with a Euclidean minimum-norm estimator, especially after a small covariance shift.

Flat covariance at $p\gg n$ makes the noise term small, but Section C shows that fixed nonzero isotropic signal remains largely unidentified. Conversely, anisotropy does not automatically make overfitting benign. The spectral conditions must hold along a sequence of statistical problems, with signal assumptions checked separately. A finite simulation can test mechanisms but cannot establish asymptotic consistency.

The independence of covariance-eigenbasis coordinates is particularly restrictive for sine/cosine random features constructed from a common low-dimensional predictor vector. We use these results to motivate diagnostics rather than claiming that the theorem automatically proves the financial estimator generalizes. Weak return predictability, heavy tails, serial dependence, changing covariance, and changing $f_*$ all require additional arguments.

Gradient descent on unregularized least squares, initialized at zero with a stable step size and run to convergence, stays in the row space because its gradient is $X^\top(Xb-y)/n$. SVD coordinates converge to the minimum-norm solution. This is implicit regularization induced by the algorithm and parameterization. Nonzero initialization preserves a null-space component; early stopping changes spectral filters; rescaling features changes the relevant norm. Explicit ridge instead specifies a penalty and generally does not interpolate when $\lambda>0$.

## G. Random Fourier features and the kernel connection

Let a continuous real shift-invariant positive-definite kernel be $k(g,g')=\psi(g-g')$, normalized so $\psi(0)=1$. Bochner's representation yields a probability measure $\rho$ with

\[
\psi(\delta)=\int e^{i\omega^\top\delta}\,d\rho(\omega)
=\mathbb E_\omega\cos(\omega^\top\delta).
\]

For $m$ independent draws $\omega_j\sim\rho$, define $P=2m$ features

\[
\phi_P(g)=\frac1{\sqrt m}
[\cos(\omega_1^\top g),\sin(\omega_1^\top g),\ldots,
\cos(\omega_m^\top g),\sin(\omega_m^\top g)]^\top.
\]

The identity $\cos a\cos b+\sin a\sin b=\cos(a-b)$ gives

\[
\phi_P(g)^\top\phi_P(g')
=\frac1m\sum_{j=1}^m\cos(\omega_j^\top(g-g')),
\quad
\mathbb E_\omega[\phi_P(g)^\top\phi_P(g')]=k(g,g').
\]

The normalization is $1/\sqrt{P/2}$, not $1/\sqrt P$, for this paired map. An alternative $P$-coordinate construction is $\sqrt{2/P}\cos(\omega_j^\top g+b_j)$, $b_j\sim U[0,2\pi]$. Averaging over the phase proves the same expectation. These constructions underlie [Rahimi and Recht's original random-feature method](https://pages.cs.wisc.edu/~brecht/papers/07.rah.rec.nips.pdf).

For a fixed pair, the paired summands lie in $[-1,1]$, so their Monte Carlo average obeys a Hoeffding bound $\Pr(|\phi(g)^\top\phi(g')-k(g,g')|>\epsilon)\leq2\exp(-m\epsilon^2/2)$. This is pointwise approximation, not automatically uniform approximation over all future inputs, and not a forecast-risk guarantee. A uniform statement needs additional conditions and a covering argument.

For the Gaussian kernel $\exp(-\|g-g'\|^2/(2\ell^2))$, draw $\omega\sim N(0,\ell^{-2}I)$. Bandwidth changes the function class, not just the number of features. Train-only scaling of raw predictors changes the implied geometry. Fix hidden weights before fitting responses; redraw only according to a declared seed protocol. Sine and cosine of the same projection are dependent, and all feature coordinates share the underlying $g$. Treating these columns as independent Gaussian observations is unjustified.

For a feature matrix $\Phi$, ridge predictions have dual form

\[
\hat f(g_0)=k_P(g_0,G)^\top(K_P+n\lambda I)^{-1}y,
\quad K_P=\Phi\Phi^\top,
\]

without an intercept; use centered features and add the training mean for the intercept version. As the approximate kernel converges, this connects random-feature ridge to kernel ridge when the required limits are controlled. Taking $P\to\infty$, $n\to\infty$, and $\lambda\downarrow0$ in different orders can yield different behavior. For fixed positive $\lambda$, the regularized inverse is stable; this argument is harder in the ridgeless limit.

The predictor $g\mapsto\hat a+\hat b^\top\phi_P(g)$ is nonlinear in the original fixed information set but linear in fitted output coefficients. It resembles a two-layer network with fixed hidden weights; no hidden representation is learned from outcomes. This does not make its theory identical to a deep network trained end to end. Adding features adds representational functions rather than new economic information.

## H. Forecast MSE and economic performance are distinct objectives

For a common OOS date set $\mathcal T$, the benchmark-relative statistic is

\[
R^2_{\mathrm{OOS}}=1-
\frac{\sum_{t\in\mathcal T}(r_{t+1}-\hat r_{t+1|t})^2}
{\sum_{t\in\mathcal T}(r_{t+1}-\hat r^{\mathrm{HA}}_{t+1|t})^2}.
\]

The historical-average forecast uses only returns available at $t$; the benchmark's window must be stated. Compare every model on the same dates. Do not average per-period or per-seed $R^2$ and call it the pooled statistic without documenting that choice.

With excess market return $r_{t+1}$, a preannounced trading rule chooses $w_t$, measurable using information $\mathcal F_t$, and earns $q_{t+1}=w_t r_{t+1}$ before costs. Its Sharpe ratio is $\mathbb E[q]/\sqrt{\operatorname{Var}(q)}$. This objective depends on return–weight interaction, calibration, volatility, constraints, and costs, rather than solely on point forecast error. Conditional mean–variance utility with conditional mean $\mu_t$, variance $v_t$, and risk aversion $a>0$ has one-period optimal unconstrained weight $w_t=\mu_t/(a v_t)$. Minimizing unweighted forecast MSE does not directly optimize this allocation objective.

Here is an exact arithmetic counterexample, **not a backtest or claim that future returns are known**. Suppose four previously issued forecasts are evaluated against returns $r=(.01,.02,-.01,-.02)$. Let model A forecast $r$ exactly and model B forecast $(.015,.015,-.015,-.015)$. Under the same rule $w=\hat r$, no costs, and sample standard deviation with divisor $T-1$:

| Quantity | Model A | Model B |
|---|---:|---:|
| Forecast MSE | 0 | 0.000025 |
| Strategy returns | $(.0001,.0004,.0001,.0004)$ | $(.00015,.00030,.00015,.00030)$ |
| Mean strategy return | 0.00025 | 0.000225 |
| Sample standard deviation | 0.00017320508 | 0.00008660254 |
| Sample Sharpe, unannualized | 1.44337567 | 2.59807621 |

Thus A has strictly better forecast loss while B has better Sharpe. A's magnitude-dependent allocation creates more dispersion. These four observations demonstrate a logical non-equivalence, not a statistical superiority claim. The arithmetic was executed and saved in [economic_counterexample.csv](../artifacts/theory/economic_counterexample.csv), with inputs and reproduction expressions in its [manifest](../artifacts/theory/manifest.json). It is directly reproducible with NumPy's `mean` and `std(ddof=1)`.

Positive constant rescaling of *an entire fixed strategy return series* leaves its frictionless Sharpe unchanged. Time-varying forecast normalization, leverage caps, volatility targeting, sign restrictions, changing cash exposure, and transaction costs can change it. With the simple convention $q^{\mathrm{net}}_{t+1}=w_t r_{t+1}-c|w_t-w_{t-1}|$, transaction costs reduce each realized payoff for $c\geq0$, though the resulting Sharpe need not be monotone because the denominator also changes. A more exact self-financing turnover definition should account for drifted weights and financing where material.

A constant long position in a market with positive unconditional premium can earn positive Sharpe with no incremental return information. Likewise, negative benchmark-relative OOS $R^2$ can coexist with positive strategy Sharpe. Neither is a contradiction. Alpha requires a declared comparison or risk model and uncertainty assessment, not just profitable exposure.

For random-feature realizations $s=1,\ldots,S$,

\[
\frac1S\sum_s\frac{\bar q_s}{\hat\sigma(q_s)}
\ne
\frac{\overline{S^{-1}\sum_s q_s}}{\hat\sigma(S^{-1}\sum_s q_s)}
\]

in general, because the variance of the averaged series includes cross-realization covariances. Averaging forecasts before a nonlinear allocation rule is another distinct object. Seeds share the same historical return path and are not independent market histories. Ex post seed selection or ex post demeaning must not be presented as a deployable strategy.

## I. Time-series generalization and uncertainty

The forecasting target is $r_{t+1}$ from predictors available at $t$. If a published predictor value is only released later, the row must be lagged to its actual availability or the exercise labeled as using revised/end-of-period data. A chronological index alone cannot establish real-time availability. Each rolling training pair is an already realized $(g_s,r_{s+1})$ with $s+1\leq t$. Features, transformations, missing-data rules, and tuning must be fitted using that training history or an inner chronological validation split.

Serial dependence changes uncertainty even when the marginal sample count is unchanged. For a covariance-stationary scalar loss differential $d_t$, define autocovariances $\gamma_h=\operatorname{Cov}(d_t,d_{t-h})$. The exact variance of its average is

\[
\operatorname{Var}(\bar d)=\frac1T\left[\gamma_0+2\sum_{h=1}^{T-1}(1-h/T)\gamma_h\right].
\]

When autocovariances are absolutely summable, the long-run variance is $\Omega=\gamma_0+2\sum_{h\geq1}\gamma_h$. Under additional weak-dependence and moment conditions, a central limit theorem gives $\sqrt T(\bar d-\mathbb E d)\Rightarrow N(0,\Omega)$. A HAC estimator truncates/tapers estimated autocovariances; Newey–West uses Bartlett weights. Neither a sandwich estimator nor a block bootstrap repairs a changing estimand under a structural break. [Newey and West](https://www.nber.org/papers/t0055) establish a positive-semidefinite HAC construction and its consistency under specified conditions.

For estimating this *particular mean*, one can define the variance-equivalent approximation $T_{\mathrm{eff}}\approx T\gamma_0/\Omega=T/(1+2\sum_h\rho_h)$. It is statistic-specific, may exceed $T$ under negative dependence, and is not the rank of the training design. Do not move the algebraic interpolation threshold by replacing $N$ with a heuristic effective sample size. Serial dependence can still worsen singular-value behavior and inflate forecast-evaluation uncertainty.

Random-fold cross-validation lets future regimes enter training and is inappropriate for the chronological forecasting question. Use expanding or rolling training windows and nested time-ordered tuning. Purging or gaps are needed when target horizons overlap or feature construction otherwise crosses fold boundaries. A single locked test period is distinct from repeated exploration over the same OOS path.

Moving-block or stationary bootstrap samples contiguous observations to preserve local dependence, using the same resampled dates across compared models. Block length is a tuning choice; report sensitivity and the stationarity/mixing assumptions. A bootstrap of saved OOS losses measures evaluation uncertainty conditional on the fitted forecasting procedure. A full resampling-and-refitting pipeline addresses an additional source of estimation variability and must preserve chronology. Neither permits treating each feature seed–date cell as an independent observation. The block-bootstrap motivation is classical; see [Künsch (1989)](https://doi.org/10.1214/aos/1176347265).

For a stationary monthly strategy with autocovariance $\gamma_h^q$, the variance of a sum of $K$ returns is $K\gamma_0^q+2\sum_{h=1}^{K-1}(K-h)\gamma_h^q$. Its mean is $K\mu_q$, so the Sharpe of the summed return is

\[
\mathrm{SR}_K=\frac{\sqrt K\,\mathrm{SR}_1}
{\sqrt{1+2\sum_{h=1}^{K-1}(1-h/K)\rho_h^q}}.
\]

The familiar $\sqrt{12}$ multiplier for monthly returns requires zero relevant serial covariances under this additive aggregation. It is not the exact Sharpe of compounded annual returns. See [Lo (2002), author publication page](https://alo.mit.edu/publications/page/18/) for the effects of dependence and time aggregation on Sharpe inference.

Structural breaks, changing risk premia, volatility shifts, and changing predictor covariance can make a large minimum-norm model especially fragile: the distribution that made fitted noise harmless may disappear. The synthetic nonstationarity experiments investigate this failure mechanism. Historical market-timing experiments assess one realized dependent series; they do not prove an i.i.d. asymptotic theorem or a universal market law.

## Defensible interpretation checklist

1. An interpolation peak is a measured risk pattern; it does not establish a universal double-descent theorem.
2. Small or decreasing ridgeless risk must be distinguished from excess risk tending to zero.
3. A large feature count must be reported with rank, penalty convention, EDF, and normalization.
4. Good prediction risk does not establish incremental economic value.
5. An empirical failure to detect incremental value is not proof that the true effect is exactly zero.
6. Every project-specific empirical conclusion belongs in executed-result documents, with data, seed, configuration, uncertainty, and artifact provenance.
