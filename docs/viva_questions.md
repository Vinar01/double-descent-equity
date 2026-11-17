# Viva questions with defensible oral answers

The mathematics below is derived in [the theoretical foundations](theoretical_foundations.md). “Our empirical result” refers to a saved executed artifact, not a paper's reported number. Empirical answers are grounded in [synthetic results](synthetic_results.md), [historical medium results](../artifacts/historical_medium/summary.csv), and [the large-P ablation](../artifacts/historical_large_p/summary.csv). See [interview notes](interview_notes.md) for exact row identifiers and uncertainty conventions.

1. **Why does classical bias–variance intuition appear to fail?**

   The identity does not fail. What fails is the extra intuition that variance must increase monotonically with parameter count. Near interpolation small singular values amplify noise; beyond it, the geometry of the minimum-norm solution can reduce the noise contribution. Bias and variance must be defined under a stated conditioning and averaging scheme.

2. **Does double descent contradict bias–variance decomposition?**

   No. For a fresh independent test response, expected squared loss still equals squared bias plus estimator variance plus test noise. Double descent describes how their sum changes along a model sequence. Neither component is required to be monotone along that sequence.

3. **How can an estimator that exactly fits noise generalize?**

   Training fit and population risk measure different things. Under favorable covariance geometry, the coefficients used to fit noise can lie in many directions carrying little probability-weighted test variation. The exact conditional prediction risk contains a covariance-weighted bias and a noise trace; both, rather than training error alone, determine performance.

4. **What exactly is the interpolation threshold?**

   It is where the model can first fit every training response, meaning the relevant design has row rank equal to its number of response constraints. For a generic uncentered linear design this occurs around $p=n$. With an unpenalized intercept and centered slope features, generic interpolation requires $p\geq n-1$. Correlation, duplicates, and numerical rank can change the observed location.

5. **Why does minimum norm matter?**

   For $p>n$, every full-row-rank interpolant can be written as $X^\dagger y+v$, $v\in\ker X$. Row and null spaces are orthogonal, so its squared norm is $\|X^\dagger y\|^2+\|v\|^2$. Choosing $v=0$ resolves non-identifiability without adding arbitrary null-space coefficients. Its predictive merit still depends on the covariance and signal.

6. **Is the minimum-norm solution always best?**

   No. It minimizes a Euclidean coefficient norm subject to least-squares fit, not population prediction risk or trading loss. A different metric, prior, positive ridge penalty, or known signal structure can improve prediction. Feature scaling changes the norm and therefore the implicit preference.

7. **What happens when noise variance increases?**

   In the correctly specified homoskedastic model, the noise contribution to conditional excess risk scales linearly with $\sigma^2$. Near interpolation its amplification can be severe. Positive ridge usually becomes more valuable, but the optimal penalty also depends on signal, design, normalization, and the selection objective.

8. **What if features are highly correlated?**

   Correlation changes singular values and population covariance eigenvectors. Small singular values can make unregularized fitting unstable; redundant columns can also lower rank. Correlation is not automatically harmful or helpful: covariance-weighted test risk and signal alignment are the relevant quantities.

9. **What if all covariance eigenvalues are equal?**

   For Gaussian isotropic design, expected excess risk is $\sigma^2p/(n-p-1)$ for $p<n-1$ and $\tau^2(1-n/p)+\sigma^2n/(p-n-1)$ for $p>n+1$. The variance falls beyond interpolation but the signal bias rises. As $p/n\to\infty$ with fixed nonzero signal, the estimator approaches null prediction risk, so this alone is not risk-consistent benign overfitting.

10. **Does rapid eigenvalue decay guarantee benign overfitting?**

    No. Rapid decay may leave too few comparable low-variance directions to absorb fitting noise. A favorable regime needs both a well-estimated signal component and a broad enough tail. Strong regularization may perform well under a rapidly decaying spectrum even when ridgeless interpolation does not.

11. **What if the true signal lies in low-variance directions?**

    The estimator may need large coefficients to express that signal. Ridge shrinks those directions strongly and minimum norm may prefer alternatives, creating bias. Small training variance also makes the direction hard to identify; a covariance shift can expose its error. Parameter norm alone cannot determine its prediction importance.

12. **What if $n$ increases while $p$ remains fixed?**

    Under a stable correctly specified full-rank model and suitable moments, we eventually return to ordinary low-dimensional estimation. Gaussian OLS excess risk behaves as $\sigma^2p/n$. This is a different asymptotic regime from $p/n\to\gamma>0$; conclusions from one limit cannot be substituted into the other without checking assumptions.

13. **What happens as ridge $\lambda\downarrow0$?**

    With objective $\|y-Xb\|^2/n+\lambda\|b\|^2$, the SVD filter is $s/(s^2+n\lambda)$. It converges to $1/s$ for positive singular values and zero on the null space, producing the minimum-norm least-squares solution. A numerical cutoff must be documented because it can truncate mathematically positive directions.

14. **How does implicit regularization differ from ridge?**

    Ridge explicitly penalizes the coefficient norm. Zero-initialized gradient descent on unregularized least squares stays in the row space and, with stable steps and convergence, selects minimum norm. Early stopping, initialization, preconditioning, and coordinate scaling alter that implicit selection.

15. **Why can nominal and effective complexity differ?**

    For fixed ridge tuning, EDF is $\sum_jd_j/(d_j+\lambda)$, plus one for an unpenalized intercept. Thousands of columns can each have almost zero response sensitivity under strong shrinkage. EDF describes a linear smoother conditional on its design and tuning; it does not include all hyperparameter-search complexity or fully describe extrapolation.

16. **Why might high-dimensional ridge behave like a historical average?**

    With an unpenalized intercept, training centering gives $\hat r=\bar y+(x-\bar x)^\top\hat b$. As the penalty dominates all sample covariance eigenvalues, $\hat b\to0$, so the forecast tends to the training mean. Without an intercept the corresponding limit is zero. This makes benchmark and intercept choices economically consequential.

17. **What if the predictors contain no signal?**

    Conditional mean forecasts cannot improve population MSE over the true unconditional mean under a stable zero-signal DGP. Finite samples can still show chance gains after trying many configurations. A model may earn positive market-timing Sharpe through positive average market exposure. A null experiment should preserve relevant dependence and repeat the full selection procedure.

18. **Why do random Fourier features approximate kernels?**

    A normalized continuous shift-invariant positive-definite kernel is an expectation of complex exponentials over a nonnegative spectral probability measure. Paired sine/cosine features turn each inner product into $\cos(\omega^\top(g-g'))$. Averaging independent projection draws estimates that expectation. For $P=2m$ paired coordinates the normalization is $1/\sqrt m$.

19. **Does the argument apply to an arbitrary neural network trained end to end?**

    No. Random-feature regression learns output coefficients while holding hidden projections fixed. A trained network changes its representation and optimization geometry. Some specialized linearization regimes connect them, but those assumptions must be established rather than assumed from a large parameter count.

20. **Can double descent occur without economic predictability?**

    Yes. Test risk can fall after an interpolation peak even when the predictors have no conditional-mean information. The model might simply become less harmful as its noise contribution declines. To claim economic value we need common-date comparisons to meaningful forecasts and trading benchmarks with costs and uncertainty.

21. **Can negative OOS $R^2$ coexist with positive Sharpe?**

    Yes. OOS $R^2$ compares squared errors to a declared forecasting baseline. Sharpe compares strategy mean return to strategy volatility. A constant long market position can earn positive Sharpe while its implicit forecast is less well calibrated than the historical average. Positive exposure is not incremental predictive alpha.

22. **Does positive Sharpe demonstrate alpha?**

    No. It can reflect market premium, volatility timing, momentum, leverage conventions, or chance. Alpha requires a specified benchmark or risk model, a properly timed strategy, and uncertainty reflecting dependence and search. In this project the core application is aggregate market timing, not stock-level cross-sectional selection.

23. **Why is average Sharpe different from Sharpe of an average strategy?**

    Sharpe is nonlinear. The average strategy's variance includes covariance between feature realizations, whereas the average of their individual Sharpe ratios does not. An ensemble can reduce realization-specific variation. Both summaries can be useful but they describe different strategies, and seeds do not create independent return histories.

24. **What changes when an intercept is included?**

    Correct training centering with an added-back mean is equivalent to an unpenalized intercept. It separates average return from slope prediction, adds one EDF, and changes strong-shrinkage behavior from zero to the training mean. Demeaning the whole OOS forecast using its eventual mean is a separate ex post operation and can introduce future information.

25. **How can nonstationarity invalidate the favorable theory?**

    The population covariance, conditional mean, noise scale, or availability mechanism may change. Directions that were unimportant under the training distribution may become important. A small in-distribution risk theorem does not control that shift. Rolling windows trade less stale data for fewer observations and greater estimation noise.

26. **What is temporal dependence doing here?**

    It affects training geometry and the sampling variation of evaluation statistics. A loss differential can be serially correlated because regimes persist and rolling estimators overlap. Confidence intervals should estimate long-run variation or use justified dependent resampling. No universal correction converts all aspects of a time series to one effective sample size.

27. **Why avoid random-fold cross-validation?**

    It trains on future regimes when evaluating earlier forecasts, violating the deployment question. Use rolling or expanding training with inner time-ordered validation. Gaps or purging may be needed for overlapping targets. All scaling and missing-value choices must be fitted inside the appropriate training split.

28. **Why might a nonlinear model win in simulation but not financial data?**

    Simulation supplies known structure, controlled signal-to-noise ratio, and a stable distribution. Historical predictors may carry weaker signal, measurement error, revisions, and breaks. The simulated mechanism can validate an estimator while giving no evidence that the same mechanism governs market returns.

29. **What is the strongest baseline?**

    There is no universally strongest one. The minimum required baseline is a historical average on the same dates, window, and target. Also compare a correctly specified intercept-only model, regularized linear predictors with chronological tuning, and transparent timing benchmarks. The decisive comparison is the best predeclared credible baseline, not whichever weak baseline makes complexity look favorable.

30. **How would you test a momentum explanation?**

    Construct a prespecified past-return timing signal using information available before trading. Compare forecasts and strategy returns on the same dates, then assess whether the complex strategy adds performance after controlling for that signal and market exposure. Include volatility timing, transaction costs, and subperiod uncertainty. Correlation alone does not establish a causal mechanism.

31. **How does ridge change the interpolation peak?**

    It replaces the unbounded least-squares inverse factor $1/s$ by $s/(s^2+n\lambda)$. Positive ridge limits sensitivity to nearly singular directions and can smooth or eliminate the peak. Whether it improves total prediction loss depends on the added bias. A tuned ridge curve also requires honest tuning rather than selecting on the plotted test set.

32. **Does an effective sample size change $P/N=1$?**

    Not algebraically. The interpolation threshold is determined by rank and the number of training response constraints. A variance-equivalent effective sample size applies to a specific statistic and dependence structure. Report it separately; dependence may still change conditioning and uncertainty.

33. **Can overparameterization increase robustness?**

    It can reduce some instability associated with a narrow interpolation bottleneck and average random-feature approximation error. That is conditional evidence about specified perturbations. It does not establish robustness to covariate shift, adversarial directions, heavy tails, or a changed return-prediction relationship.

34. **When can overparameterization reduce robustness?**

    It can distribute fitted noise into weakly identified directions, become sensitive to feature scaling, or exploit unstable signals. Distribution shifts can make previously negligible directions important. Compare perturbation and regime-shift loss directly rather than inferring robustness from low average training-distribution error.

35. **Why do the three requested papers disagree?**

   Their claims must be compared at the level of target risk, benchmark, intercept, tuning, feature scaling, and aggregation. A claim about a falling ridgeless curve is different from a claim about incremental OOS predictability or an investable ensemble. Papers A and B were read in full. The latest full Paper C could not be obtained; accessible author slides and indexed extracts support a partial critique review. Its latest detailed claims remain unverified, as the source audit states.

36. **Which published claims do our experiments support?**

   The synthetic nested DGP supports an interpolation peak and second descent while a smaller correctly specified model remains better. The historical medium run's N=120/P=600/intercept/CV ensemble has HA-relative R² 0.001039 over 1940–2020, but its paired loss interval [−0.014255, 0.014731] includes zero. The 12,000-feature strong-ridge intercept ablation converges almost to HA. These support geometry and benchmark-sensitivity mechanisms; they do not resolve all published claims or establish exact replication.

37. **How would you reproduce a theoretical result mathematically?**

    State the data model, estimator, conditioning, moment assumptions, dimension sequence, and risk definition. Derive a finite-sample identity when possible, then justify averaging and limits. For isotropic Gaussian regression, the projection bias and inverse-chi-square moment yield exact finite-sample formulas; they also expose the infinite expectation at the threshold. Simulations can check consequences but do not replace proof.

38. **What assumptions cannot be verified from a historical sample?**

    Exact stationarity, independence of future observations, the full population covariance spectrum, true conditional signal, and asymptotic scaling cannot be established conclusively from one finite path. We can examine diagnostics and sensitivity. Those checks support plausibility, not certainty about unobserved regimes.

39. **What would falsify the virtue-of-complexity hypothesis here?**

    State the claim in testable terms first. For example, predeclare that increased complexity must improve held-out forecast loss and net timing value over tuned simple baselines under matched information and risk. Persistent failure across the declared holdout and robustness checks weakens that empirical claim. A wide confidence interval is inconclusive rather than proof of no effect.

40. **What is our original contribution?**

   An independently implemented and executed mechanism audit connects rank, shrinkage, intercept treatment, aggregation, and financial benchmarks. Known-DGP experiments identify conditional complexity benefits; historical matched forecasts reveal small uncertain incremental gains and strong-shrinkage benchmark convergence. This is an original experimental synthesis and implementation, not invention of double descent or a new proved financial theorem. The exact-latest-Paper-C audit remains incomplete.

41. **Why is the model's ridge formula using $n\lambda$?**

    The objective divides the squared-error sum by $n$. Differentiation therefore gives $X^\top X+n\lambda I$. A library that minimizes an unnormalized sum of squares uses an equivalent parameter $\alpha=n\lambda$. A common variable name does not make numerical grids comparable.

42. **Can a finite simulation estimate the expected peak accurately?**

    Not at the Gaussian dimensions where the relevant inverse moment is infinite. For nonzero noise this includes $p=n-1,n,n+1$ in the uncentered model. Each draw may be finite, but the empirical mean is dominated by rare near-singular draws and need not stabilize. Report medians, quantiles, realized maxima, and the theoretical divergence caveat.

43. **Why might the left branch fail to descend in a synthetic linear example?**

    If every feature dimension defines a correctly specified model with fixed signal norm and noise, there is no declining approximation error. The OLS variance rises with dimension. A full classical first descent requires a nested omitted-signal or approximation setup. We must distinguish changing fitted models within one DGP from regenerating a different DGP for each dimension.

44. **Does EDF account for choosing the penalty on the same data?**

    The usual trace formula holds conditional on a fixed design and fixed penalty. Choosing the penalty using responses adds selection dependence, which that trace does not fully measure. Nested chronological validation and a locked evaluation period address a different issue from merely reporting EDF.

45. **Are larger normalized random-feature dictionaries automatically equivalent to weaker regularization?**

    No. Under kernel normalization the feature Gram matrix has a controlled limiting scale as the dictionary grows. Without that normalization its scale typically grows, changing the effective penalty at a fixed numeric value. Report both the exact map and the objective. A normalization ablation can distinguish capacity from an unintended shrinkage change.

46. **Why use the dual solver?**

    For $p\gg n$, solving an $n\times n$ Gram system is far cheaper than solving a $p\times p$ system. The primal and dual expressions are algebraically identical for positive ridge. We compare them numerically on small designs and use SVD for minimum norm rather than forming a huge explicit inverse.

47. **Can we count each random-feature seed as a new financial sample?**

    No. Different seeds share the same observed returns and much of the same information. They measure algorithmic variability conditional on history. Economic uncertainty needs time-series variation, and paired model comparisons should preserve common dates and shared shocks.

48. **Do trading costs always reduce Sharpe?**

    They reduce each payoff under a nonnegative additive cost convention and fixed weights. They also change dispersion, so the ratio of mean to standard deviation need not be monotone in every finite sample. Report gross and net returns, turnover, and the cost convention; do not assert monotonic Sharpe without examining the ratio.

49. **What is the project's strongest verified numerical finding?**

   One clear controlled finding is the nonlinear DGP at N=64 and fixed lambda 0.01: P=256 RFF test MSE 1.292180 versus linear 1.743147, with paired difference −0.450966 and MCSE 0.025868 across 20 seeds on a common independent bank. Historical evidence is more qualified: the N=120/P=600/CV Sharpe difference from HA at a 10 bp turnover cost is −0.031943 with interval [−0.133090, 0.055877]. These are separate simulation and historical statements, with different uncertainty interpretations.

50. **How would you explain this project in a quantitative interview?**

   “I investigated when increasing model dimension changes generalization through geometry and shrinkage, and whether it adds information beyond credible timing baselines. Controlled simulations show conditional approximation gains, while our revised-vintage market-timing reproduction shows uncertain incremental economic value and near-HA behavior under strong shrinkage.” Follow that with the exact saved comparison and its limits. This is aggregate market timing, not a completed stock-selection alpha study.
