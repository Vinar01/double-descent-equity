# Double descent and benign overfitting in equity return prediction

An extensive mathematical study presentation and teaching companion. Prepared 25 November 2026. This is a self-study course rather than the final timed classroom talk. Slide numbers match the live presentation. The teaching notes below also appear in its speaker notes.

The project asks when increasing fitted dimension improves prediction, and when that improvement provides economic value beyond a properly specified simple benchmark. It studies aggregate US market timing, not stock-level cross-sectional alpha. Numerical findings below come from the completed project runs. Theory examples and hand calculations are explicitly separate from historical evidence.

**How to use this course.** Read the slide first, try to explain its equation aloud, then read the teaching notes. Work through the numerical examples before opening the experiment tables. A derivation establishes the displayed finite calculation. A theorem summary reports a source result under its assumptions. A proof sketch deliberately omits technical steps. The full random-matrix and probability proofs in the cited papers are not reproduced here.

**Source keys.** [A] Kelly, Malamud and Zhou, *The Virtue of Complexity in Return Prediction*, Journal of Finance 79(1), 2024, 459–503, [journal DOI](https://doi.org/10.1111/jofi.13298), [author-hosted full text](https://economics.yale.edu/sites/default/files/2024-01/The%20Journal%20of%20Finance%20-%202023%20-%20KELLY%20-%20The%20Virtue%20of%20Complexity%20in%20Return%20Prediction%20%281%29.pdf). [B] Guo, Huang, Li and Yu, *(Mis)Understanding Benign Overfitting in Equity Return Prediction*, [arXiv v1, 24 August 2026](https://arxiv.org/html/2608.23761v1). [C] Buncic, *Simplified: A Closer Look at the Virtue of Complexity in Return Prediction*, [author page](https://www.danielbuncic.com/), [SSRN record](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5239006). C's October 2025 author slides and accessible extracts were reviewed. The March 2026 full paper remains inaccessible and has not been read. [H] Hastie, Montanari, Rosset and Tibshirani, *Surprises in High-Dimensional Ridgeless Least Squares*, [author manuscript](https://www.stat.berkeley.edu/~ryantibs/papers/ridgeless.pdf). [BO] Bartlett, Long, Lugosi and Tsigler, *Benign Overfitting in Linear Regression*, [full text](https://arxiv.org/html/1906.11300v2). [RF] Rahimi and Recht, *Random Features for Large-Scale Kernel Machines*, [paper](https://pages.cs.wisc.edu/~brecht/papers/07.rah.rec.nips.pdf). [D] [Amit Goyal's official data page](https://sites.google.com/view/agoyal145).

**Local evidence.** [Project account](PROJECT_WORK_AND_FINDINGS.md), [theory](docs/theoretical_foundations.md), [research report](reports/research_report.md), [source audit](docs/source_audit.md), [reproduction protocol](docs/reproduction_protocol.md), [numerical results](docs/results.md), [synthetic results](docs/synthetic_results.md). Source copies remain local research material. This guide explains their ideas in original wording and does not redistribute their full text.

## Course map

- Part 1. The research question: S001–S004
- Part 2. Probability and learning prerequisites: S005–S012
- Part 3. Linear algebra of overparameterization: S013–S025
- Part 4. Bias, variance and exact double-descent mathematics: S026–S037
- Part 5. Ridge, intercepts and effective complexity: S038–S049
- Part 6. Generalization theory and benign spectra: S050–S058
- Part 7. Nonlinear prediction through random Fourier features: S059–S066
- Part 8. Paper A in detail: S067–S078
- Part 9. Papers B and C and the disagreement: S079–S090
- Part 10. The financial data and forecasting pipeline: S091–S099
- Part 11. From a forecast to an investment outcome: S100–S105
- Part 12. Uncertainty and research inference: S106–S110
- Part 13. Controlled synthetic experiments: S111–S122
- Part 14. Historical findings and mechanism checks: S123–S138
- Part 15. Computation, reproducibility and research limits: S139–S144
- Part 16. Worked exercises and oral-defense answers: S145–S159
- Part 17. Reference map: S160–S162

# Part 1. The research question

## S001 · Double descent in equity return prediction
### On the slide
An extensive mathematical study course
Foundations, research papers, experiments and economic interpretation
### Teaching notes
The central question is conditional: when can a model with more fitted coefficients than training observations generalize, and when can its forecasts improve investment outcomes? We will first understand the estimator, then the probability model, then the financial experiment. That order matters because an impressive backtest cannot establish a statistical theorem, and a correct theorem does not establish profitable trading on this dataset. You do not need prior finance knowledge. You do need patience with vectors, expectations and conditioning. Each prerequisite appears before we use it. The course requirements in the original project request motivate the mathematical depth. No unseen course syllabus or lecture memory is assumed.

## S002 · Four questions with different answers
### On the slide
Double descent describes a risk curve as fitted dimension changes.
Benign overfitting describes interpolation with small excess risk.
Effective complexity measures the estimator after shrinkage.
Economic value compares an implementable strategy with a benchmark.
### Teaching notes
A curve can fall after interpolation while remaining worse than a simple predictor. A model can interpolate with finite risk without being consistent. A 12,000-column ridge model can behave almost like a sample mean. A forecast can improve squared error yet increase trading costs enough to lower net Sharpe. These statements concern different mathematical objects. Keep asking which object a claim concerns: the shape of risk, its level relative to the noise floor, sensitivity to data, or investment utility. This prevents the most common mistake in this literature, treating one positive observation as an answer to all four questions.

## S003 · Competing explanations
### On the slide
H1: extra nonlinear features recover genuine conditional-mean structure.
H2: interpolation generalizes, but adds little economic information.
H3: intercepts, shrinkage, benchmarks or selection explain apparent gains.
Several mechanisms can operate together.
### Teaching notes
These hypotheses are diagnostic explanations, not mutually exclusive probability models. H1 predicts gains on a known nonlinear synthetic DGP and potentially robust historical improvements. H2 predicts a post-interpolation decline without reliable benchmark improvement. H3 predicts large changes when an intercept, comparable aggregation or a stronger benchmark enters. An intercept is particularly revealing because the equity premium can have a positive mean even if predictors contain no information about deviations from that mean. We therefore change one methodological choice at a time. A favorable configuration remains part of the evidence, but selecting it after looking at many outcomes weakens its confirmatory meaning.

## S004 · The evidence ladder
### On the slide
Algebra establishes an estimator under stated assumptions.
Synthetic experiments reveal mechanisms with known truth.
Historical experiments evaluate one information set and protocol.
Independent evidence must survive benchmark and uncertainty checks.
### Teaching notes
The three levels complement each other. In a synthetic experiment we know the regression function and noise variance, so we can measure excess risk directly. With historical returns we observe only one realized path and never observe the true conditional mean. We can compare losses and strategies, but cannot read the true signal from the data. Replicating one published rounded number is a useful implementation check, not proof of the paper's broad economic interpretation. Conversely, a negative historical result does not refute a theorem whose assumptions concern an idealized distribution. The project preserves both favorable and unfavorable findings rather than forcing one narrative.

# Part 2. Probability and learning prerequisites

## S005 · One observation and one prediction
### On the slide
x ∈ ℝᴾ contains P fitted features.
y ∈ ℝ is the next outcome.
f̂_D(x) is a prediction learned from training data D.
In finance, x uses information available before the return y.
### Teaching notes
For a house-price model, x could contain area and age. For this project, the original information vector G contains 15 market predictors and x is a much larger nonlinear transformation of G. The distinction between original predictors and fitted features will become essential. A vector has an order: x₁ is a specific feature, not an interchangeable label. We write vectors as columns. A superscript T denotes transpose, so xᵀβ is the scalar sum of feature values times coefficients. The subscript D on the prediction reminds us that changing the training sample changes the fitted function. Later expectations over D describe that source of randomness.

## S006 · The conditional mean and unpredictable noise
### On the slide
y = f★(x) + ε
f★(x) = E[y ∣ x]
E[ε ∣ x] = 0
Noise can have nonconstant variance σ²(x).
### Teaching notes
This decomposition is always available for square-integrable y when f★ is the conditional mean. It does not assert that ε is independent of x. For example, average returns can be constant while their variance is larger in crises. The zero conditional mean removes systematic forecastable information from ε, but its scale can still depend on x. A linear model adds the restriction f★(x)=xᵀβ★, possibly with an intercept. If that restriction fails, we have model misspecification. The financial problem asks whether nonlinear transformations of G approximate f★ better than simple alternatives. It cannot assume that f★ is rich merely because we construct many features.

## S007 · Why squared loss targets the conditional mean
### On the slide
E[(y − a)² ∣ x] = Var(y ∣ x) + (E[y ∣ x] − a)²
The minimum occurs at a = E[y ∣ x].
The first term remains even for the oracle predictor.
### Teaching notes
Write y−a=(y−m)+(m−a), where m=E[y∣x]. Square and condition on x. The cross term is 2(m−a)E[y−m∣x]=0, leaving the displayed expression. Since a square is nonnegative, a=m minimizes conditional expected squared error. Integrating over x gives the population result. Absolute error instead targets a conditional median. Quantile loss targets a conditional quantile. Thus the loss function encodes what the prediction should estimate. Squared loss is natural for studying return conditional means and has convenient algebra, but large outliers receive large weight and its optimizer need not maximize trading Sharpe.

## S008 · Empirical risk and population risk
### On the slide
R̂_D(f) = N⁻¹ Σᵢ₌₁ᴺ (yᵢ − f(xᵢ))²
R(f) = E_new[(y − f(x))²]
Interpolation means R̂_D(f̂) = 0.
Generalization concerns R(f̂) on future observations.
### Teaching notes
The training average is observable and easy to minimize. Population risk averages over a new observation from a specified distribution. An interpolating model assigns exactly the observed labels at the observed inputs, including their realized noise. That is neither sufficient nor necessary for good future performance. To see why, memorizing a phone book solves training recall but supplies no prediction rule for unseen people. Minimum-norm interpolation adds a specific extension away from training points. Whether this extension behaves well depends on geometry and the data distribution. In finance the new observation may also follow a changed distribution, so ordinary IID generalization is already an approximation.

## S009 · Conditioning determines what an expectation means
### On the slide
Conditional on X: noise ε still varies.
Conditional on D: only the future test point varies.
Across D: both training inputs and labels vary.
Across random features: the feature map varies too.
### Teaching notes
Statements such as “expected error” are incomplete until we specify the randomness. The exact Gaussian formulas later average over the training design and noise, plus a fresh test point. An SVD risk formula conditional on X fixes the sample geometry. A seed-average historical Sharpe varies random feature weights while keeping the same return path. These are different uncertainty sources. Three random-feature seeds do not turn a century of monthly returns into three independent centuries. In the synthetic Monte Carlo, the training samples can be independent across seeds, but a fixed test bank still makes the uncertainty conditional on that bank. We label that distinction in the reported confidence intervals.

## S010 · Signal-to-noise ratio
### On the slide
For isotropic linear inputs: Var(xᵀβ★) = ‖β★‖² = τ².
Noise variance is σ².
SNR = τ² / σ².
A large feature count does not create a large SNR.
### Teaching notes
Isotropic means E[x]=0 and E[xxᵀ]=I. Then E[(xᵀβ★)²]=β★ᵀIβ★. If the covariance is Σ instead, signal variance is β★ᵀΣβ★. This matters because the same coefficient vector can be easy or difficult to learn under different feature covariances. For example, τ²=1 and σ²=0.25 gives SNR 4 in the isotropic model. The project deliberately uses strong signals in some synthetic settings to reveal mechanisms. It does not assume the historical equity premium has that SNR. Financial expected returns are often small relative to monthly volatility, making estimation error economically important.

## S011 · Expectations, covariance and averaging
### On the slide
E[Z] is a distribution-weighted average.
Var(Z)=E[(Z−E[Z])²]=E[Z²]−E[Z]².
Cov(U,V)=E[(U−EU)(V−EV)].
Independence implies zero covariance when moments exist.
### Teaching notes
For a fair die, E[Z]=(1+2+3+4+5+6)/6=3.5, even though a single die never shows 3.5. An expectation is a property of a distribution, while a sample average estimates it. Covariance measures linear co-movement and can be zero for dependent variables. For example, a symmetric mean-zero Z can have Cov(Z,Z²)=0 while Z² is completely determined by Z. Conditional expectation E[y∣x] averages outcomes within the information represented by x. The law of iterated expectations gives E[E[y∣x]]=E[y]. These ideas justify the vanishing cross terms in later risk derivations. Do not replace independence with zero covariance when a theorem needs the stronger property.

## S012 · IID observations and financial dependence
### On the slide
IID means independent draws from one common distribution.
Monthly predictors are often persistent.
Rolling fits share most of their training observations.
Distribution shifts change the target learning problem.
### Teaching notes
If two consecutive 120-month regressions share 119 months, their forecasts and estimation errors can be strongly related even if primitive return innovations are independent. Persistent valuation ratios introduce further dependence. Independence supports simple sample-average concentration and classical inverse-Wishart calculations. It does not automatically follow from using nonoverlapping monthly dates. Stationarity means a stable joint distribution through time and still permits dependence. Mixing assumptions quantify the decay of dependence and can support modified learning bounds. Our time-series inference uses paired blocks and HAC calculations to acknowledge dependence, while recognizing that neither method repairs a true structural break.

# Part 3. Linear algebra of overparameterization

## S013 · The regression matrix
### On the slide
X ∈ ℝᴺˣᴾ has one observation per row.
y ∈ ℝᴺ and β ∈ ℝᴾ.
y = Xβ★ + ε
γ = P/N measures nominal dimension relative to observations.
### Teaching notes
With N=12 and P=12,000, the design has 12 rows and 12,000 columns. Each coefficient vector produces only 12 fitted values. Many different coefficients can therefore agree on those values. Conversely, N=120 and P=15 has more equations than unknown coefficients, though correlated columns can still destroy uniqueness. The rank r is the number of independent directions actually present in X and satisfies r≤min(N,P). Therefore γ describes nominal dimension, but rank determines exact interpolation and identifiability. With an unpenalized intercept, centering the design reduces its maximum slope rank to N−1.

## S014 · Inner products, norms and prediction geometry
### On the slide
xᵀβ = Σⱼ xⱼβⱼ
‖β‖² = βᵀβ
‖v‖²_Σ = vᵀΣv
Prediction error depends on the input distribution through Σ.
### Teaching notes
The Euclidean norm measures coefficient size in the chosen coordinates. The covariance norm measures the expected squared prediction associated with those coefficients. If an error vector v points along an eigenvector with eigenvalue 100, it contributes 100‖v‖² to prediction error in that direction. Along an eigenvalue 0.001 direction, the same coefficient error contributes only 0.001‖v‖². Consequently large parameter error can coexist with small prediction error. Units matter: changing a predictor from percentages to decimals changes Euclidean coefficients and the effect of a norm penalty. Standardization is therefore part of the model, not a harmless display choice.

## S015 · Eigenvalues and principal directions
### On the slide
For symmetric Σ, an eigenvector satisfies Σqⱼ=μⱼqⱼ.
Orthogonal eigenvectors form a coordinate system.
A covariance matrix has μⱼ≥0.
Variance along qⱼ equals qⱼᵀΣqⱼ=μⱼ.
### Teaching notes
Consider Σ=diag(4,1). The coordinate axes are eigenvectors and the first direction has four times the variance of the second. A rotated covariance has tilted principal axes but the same interpretation. Symmetric matrices admit an orthonormal eigenbasis, allowing us to separate a quadratic form into weighted squared coordinates. A positive semidefinite matrix satisfies vᵀΣv≥0 for every v, which covariance does because it is an expected square. Trace is the sum of diagonal entries and also the sum of eigenvalues. For a zero-mean input, tr(Σ)=E‖x‖² is total variance. These identities connect effective dimension and prediction error to geometry.

## S016 · Singular value decomposition
### On the slide
X=U diag(s₁,…,sᵣ)Vᵀ with sⱼ>0.
The vⱼ are coefficient-space directions.
Xvⱼ=sⱼuⱼ maps them to observation-space directions.
XᵀX has eigenvalues sⱼ² in those directions.
### Teaching notes
This is the thin SVD with r=rank(X), U an N-by-r orthonormal matrix and V a P-by-r orthonormal matrix. Think of X as rotating into principal coordinates, stretching each by sⱼ and rotating into fitted-value coordinates. The decomposition separates rank, scale and direction. A tiny sⱼ means a large coefficient movement produces only a tiny training-prediction movement, so recovering that coefficient from noisy labels is unstable. The sample covariance XᵀX/N has nonzero eigenvalues sⱼ²/N. Its P-by-P version is singular whenever P>N, but the condition number of the nonzero thin spectrum can still be finite. Distinguish exact rank deficiency from poor conditioning.

## S017 · Orthogonal projections and trace identities
### On the slide
P=UUᵀ satisfies P²=P and Pᵀ=P.
It preserves the span of U and removes its orthogonal complement.
tr(AB)=tr(BA) when both products are defined.
E[zᵀAz]=tr(A E[zzᵀ]).
### Teaching notes
For a unit vector u, uuᵀz extracts z's component along u. Summing over an orthonormal basis produces the projector onto that span. Idempotence means projecting twice changes nothing further. The trace identity follows by expanding sums of entries: ΣᵢΣⱼAᵢⱼBⱼᵢ is the same sum in the other order. For the quadratic-form identity, write zᵀAz=tr(Azzᵀ), then use linearity of expectation. If z has mean m and covariance C, the result is tr(AC)+mᵀAm. These are the small algebraic tools used in noise-risk and EDF derivations. They explain why a seemingly complicated matrix expression becomes a sum over singular directions.

## S018 · Row space, null space and identifiability
### On the slide
Row(X) contains directions visible to the training observations.
Null(X) = {v : Xv = 0} contains invisible directions.
ℝᴾ = Row(X) ⊕ Null(X)
β and β + v have identical training predictions when v ∈ Null(X).
### Teaching notes
Every coefficient vector splits uniquely into orthogonal row-space and null-space components. The training loss can only see the first component. This is an identifiability issue: even a perfect numerical solver cannot infer the invisible part from these observations alone. Additional assumptions such as a prior, sparsity or smoothness select among solutions, but they add information beyond the fit equations. Minimum Euclidean norm sets the invisible component to zero. That choice is favorable when the invisible true signal has little test importance and unfavorable when it contains important predictive structure. Overparameterization creates this ambiguity even when all observed data are noiseless.

## S019 · Conditioning and numerical instability
### On the slide
Condition number κ=s_max/s_min for the positive thin spectrum.
A large κ amplifies perturbations in inverse problems.
The P×P covariance is singular when P>N.
Its exact zero eigenvalues differ from tiny positive singular values.
### Teaching notes
For a diagonal design with singular values 1 and 0.001, fitting a label perturbation 0.01 in the second observation direction changes the corresponding unregularized coefficient by 10. A well-conditioned direction changes it by only 0.01. This sensitivity explains why a tiny training residual need not mean a stable fitted rule. In a wide matrix, the full coefficient-space covariance has unavoidable null directions, while its nonzero thin spectrum can have a perfectly finite condition number. Our numerical diagnostics distinguish these facts. Ridge replaces division by small s with the bounded filter s/(s²+a), and SVD truncation handles numerical zeros. Floating-point arithmetic cannot distinguish arbitrary tiny mathematical signals from roundoff without a tolerance.

## S020 · Differentiating a quadratic regression loss
### On the slide
L(β)=N⁻¹(y−Xβ)ᵀ(y−Xβ).
Expand: N⁻¹[yᵀy−2βᵀXᵀy+βᵀXᵀXβ].
Gradient: (2/N)(XᵀXβ−Xᵀy).
Hessian: (2/N)XᵀX, which is positive semidefinite.
### Teaching notes
A gradient stacks partial derivatives with respect to all coefficients. For symmetric A, the derivative of βᵀAβ is 2Aβ because every cross-product appears twice. The constant yᵀy differentiates to zero. A zero gradient gives the normal equations. Positive semidefinite Hessian means the loss is convex, so any stationary point is a global minimizer. Strict positivity requires full column rank and produces a unique coefficient minimizer. If X has a null direction, the loss is flat along it. Adding ridge contributes 2λI to the Hessian, making it strictly positive for λ>0. This is why the ridge optimum is unique even in a wide design.

## S021 · Ordinary least squares from a derivative
### On the slide
L(β) = N⁻¹‖y − Xβ‖²
∇L(β) = (2/N)Xᵀ(Xβ − y)
XᵀX β̂ = Xᵀy
If rank(X)=P, β̂ = (XᵀX)⁻¹Xᵀy.
### Teaching notes
Expand the loss as N⁻¹(yᵀy−2βᵀXᵀy+βᵀXᵀXβ). Differentiate each term. The Hessian is 2XᵀX/N, which is positive semidefinite because vᵀXᵀXv=‖Xv‖²≥0. Thus every stationary point minimizes the convex loss. Uniqueness requires positive definiteness, equivalent to full column rank. The inverse expression is an algebraic formula, not an instruction to explicitly invert the matrix in software. QR or SVD handles numerical problems more reliably. If columns are redundant, the normal equations have multiple coefficient solutions even when N>P. The original 15 financial predictors contain exact algebraic dependencies, so this detail is practically relevant.

## S022 · Minimum-norm interpolation by constrained optimization
### On the slide
minimize ½‖β‖² subject to Xβ = y
β = Xᵀα from the Lagrangian first-order condition.
XXᵀα = y
β̂ = Xᵀ(XXᵀ)⁻¹y when rank(X)=N.
### Teaching notes
Choose L(β,α)=½βᵀβ+αᵀ(y−Xβ). Differentiating in β gives β−Xᵀα=0. Substitute into the constraint to obtain the displayed dual system. Full row rank makes XXᵀ invertible and guarantees that every y can be interpolated. Why minimum norm? Any other interpolator is β̂+v with Xv=0. Since β̂ lies in the row space, β̂ᵀv=0, so ‖β̂+v‖²=‖β̂‖²+‖v‖². The minimum occurs uniquely at v=0. If full row rank fails, exact interpolation requires y to lie in the column space. The pseudoinverse then supplies the minimum-norm least-squares solution whether exact interpolation is possible or not.

## S023 · A two-feature example of infinitely many fits
### On the slide
X = [1  1], y = 2
All solutions satisfy β₁ + β₂ = 2.
β̂_min = (1,1), with squared norm 2.
(2,0) also fits, with squared norm 4.
### Teaching notes
The row space is the line through (1,1), and the null space is the line through (1,−1). Parameterize all fits as (1+t,1−t). Their squared norm is 2+2t², minimized at t=0. Yet a future point x=(1,−1) receives prediction zero from the minimum-norm solution and prediction 2 from (2,0). Training agreement does not imply future agreement. If the true coefficient is (2,0), the minimum-norm rule has discarded a true null-space component. If future x always equals (a,a), both rules predict the same outcomes. This small example demonstrates why test covariance and signal alignment determine whether unidentified parameters matter.

## S024 · The Moore–Penrose pseudoinverse
### On the slide
X† = V D⁻¹ Uᵀ
β̂ = X†y
Small positive singular values amplify label noise.
Exactly zero singular values receive inverse value zero.
### Teaching notes
For a rank-deficient design, the pseudoinverse acts only on positive singular directions. It first projects y onto the column space, rescales by inverse singular values, then maps to coefficient coordinates. This minimizes residual norm and, among equal residual minimizers, coefficient norm. In finite precision, one must also decide which tiny singular values count as numerically zero. A relative tolerance proportional to the largest singular value and matrix dimensions avoids treating roundoff as genuine information. Changing that threshold can affect near-interpolation results. The project records rank and uses stable SVD routines rather than silently adding an arbitrary ridge penalty to something labeled ridgeless.

## S025 · Gradient descent and implicit regularization
### On the slide
βₖ₊₁ = βₖ − (η/N)Xᵀ(Xβₖ − y)
Starting at zero keeps every βₖ in Row(X).
With a stable step size, convergence selects X†y.
A nonzero initial null-space component persists.
### Teaching notes
Here the objective is half the mean squared loss, so the gradient lacks the factor two used earlier. Each update lies in the row space because it is Xᵀ times a vector. Starting at zero therefore never creates a null component. In singular direction j, the coefficient error contracts by 1−ηsⱼ²/N. A sufficient condition for convergence in all positive directions is 0<η<2N/s_max². The limit is the row-space least-squares solution, which is minimum norm. Early stopping fits high singular directions faster and acts as a different spectral filter from ridge. “Implicit regularization” describes this selection by an algorithm even without an explicit penalty. It does not guarantee that the selected solution generalizes well.

# Part 4. Bias, variance and exact double-descent mathematics

## S026 · Bias–variance decomposition at one test point
### On the slide
m(x) = E_D[f̂_D(x)]
E_D,ε[(y − f̂_D(x))² ∣ x]
= (f★(x) − m(x))² + Var_D(f̂_D(x)) + σ²(x)
### Teaching notes
Write y−f̂=(f★−m)+(m−f̂)+ε. Squaring produces three squared terms and three cross terms. The estimator deviation has expectation zero over D by definition of m. Fresh test noise has zero conditional mean and is independent of training randomness conditional on x under the standard setup. These facts remove the cross terms. If the training sample and future noise are dependent in a way not captured by x, the simple decomposition needs additional conditioning or covariance terms. Integrate over x to obtain integrated prediction risk. Bias here compares an average fitted function with truth, not the average residual in the observed sample.

## S027 · A U-shaped curve is a heuristic
### On the slide
The decomposition is an identity.
Monotone decreasing bias is an additional claim.
Monotone increasing variance is another additional claim.
An estimator changes when its solution rule changes across interpolation.
### Teaching notes
Classical intuition imagines nested models that gradually remove approximation bias while increasing estimation variance. Those trends are plausible in many underparameterized families, but they do not follow from the decomposition. Beyond interpolation, minimum-norm regression changes which directions fit the noise and how the signal projects onto the row space. Its variance can decrease as P grows. A double-descent plot therefore does not contradict the identity. It contradicts an overly broad claim that variance must always increase with nominal parameter count. Different penalties, feature scaling or model families can produce smooth monotone curves, a single descent, or several peaks.

## S028 · Conditional risk of a minimum-norm estimator
### On the slide
Π = X†X projects onto Row(X).
β̂ − β★ = −(I − Π)β★ + X†ε
Excess risk given X equals
β★ᵀ(I−Π)Σ(I−Π)β★ + σ² tr[ΣX†(X†)ᵀ].
### Teaching notes
Assume zero-mean independent training noise with covariance σ²I, a fresh independent mean-zero test input with covariance Σ, and a correctly specified linear conditional mean. Multiply the coefficient error by xᵀ and average over x: squared prediction error becomes the Σ norm of the coefficient error. Average over ε. The cross term vanishes because Eε=0. The deterministic part is signal lost in the training null space. The trace term is test-weighted amplification of training noise. To obtain outcome prediction risk, add irreducible future noise σ² when test noise is homoskedastic. This finite formula is the most useful organizing equation: favorable spectra reduce noise cost while preserving important signal directions.

## S029 · Isotropic Gaussian assumptions for an exact formula
### On the slide
Rows xᵢ are IID N(0,Iᴾ).
y = Xβ★ + ε, with independent Var(ε)=σ²I.
‖β★‖² = τ². No fitted intercept.
N and P are finite, with sufficient distance from P=N.
### Teaching notes
These assumptions permit an exact expected-risk calculation, not a universal law for financial features. Gaussian designs are rotationally invariant, so random row spaces treat all coefficient directions symmetrically. Their Gram matrices have Wishart distributions with tractable inverse moments. The noise itself needs the stated covariance and independence for this expectation, though Gaussian noise is convenient in simulations. An estimated intercept changes degrees of freedom, so do not insert an intercept into the exact formulas without revisiting the calculation. We first hold the P-dimensional correctly specified model fixed, then later explain why constructing a classical first descent requires a nested signal model.

## S030 · Underparameterized exact risk
### On the slide
P < N−1, with full column rank almost surely.
β̂ − β★ = (XᵀX)⁻¹Xᵀε
E[excess risk] = σ²P/(N−P−1)
Total risk adds σ².
### Teaching notes
Conditional on X, OLS is unbiased and its coefficient covariance is σ²(XᵀX)⁻¹. Isotropic test risk equals the trace of this covariance. Since XᵀX is Wishart with N degrees of freedom and scale I, E[(XᵀX)⁻¹]=I/(N−P−1), provided N>P+1. Taking the trace produces the displayed expression. For N=100, P=20 and σ²=1, excess risk is 20/79≈0.2532, so total risk is 1.2532. As P approaches N−1 from below, the denominator shrinks. The correctly specified formula has no approximation-bias term because all true predictors already enter this model.

## S031 · Why the inverse-Wishart denominator appears
### On the slide
A Gram inverse diagonal equals an inverse residual sum of squares.
Residual dimension is m−d+1 for m rows and d columns.
Q ∼ χ²_(m−d+1), so E[1/Q] = 1/(m−d−1).
The expectation exists only when m>d+1.
### Teaching notes
Partition a Gaussian matrix into one column z and the remaining d−1 columns Z. The Schur complement identity gives the corresponding diagonal element of (AᵀA)⁻¹ as 1/[zᵀ(I−P_Z)z]. Conditional on Z, the residual projector has rank m−d+1. Gaussian rotational invariance turns the quadratic form into a chi-square variable with that many degrees of freedom. For ν>2, integrate the chi-square density q^(ν/2−1)e^(−q/2)/[2^(ν/2)Γ(ν/2)] after dividing by q. The gamma recurrence Γ(a)=(a−1)Γ(a−1) gives E[1/Q]=1/(ν−2). Symmetry makes off-diagonal expectations zero and equalizes diagonal expectations. The moment fails when ν≤2. This explains the dangerous denominator rather than merely quoting it.

## S032 · Overparameterized exact risk
### On the slide
P > N+1
E[excess risk]
= τ²(1−N/P) + σ²N/(P−N−1)
The terms represent unidentified signal and fitted noise.
### Teaching notes
The minimum-norm estimator has row-space projection Π. Rotational symmetry gives EΠ=(N/P)I because its trace is N and no direction is preferred. Thus E‖(I−Π)β★‖²=τ²(1−N/P). For noise, ‖X†ε‖² has conditional expectation σ²tr[(XXᵀ)⁻¹]. Now XXᵀ is N-dimensional Wishart with P degrees of freedom, so its inverse expectation gives σ²N/(P−N−1). At N=100,P=200,τ²=1,σ²=0.25, excess risk is 0.5+25/99≈0.7525 and total risk is about 1.0025. The second descent can occur because the noise term falls as more directions share the interpolation burden. The signal-loss term moves the other way.

## S033 · Infinite expectation near interpolation
### On the slide
With σ²>0, expected Gaussian ridgeless risk diverges at
P = N−1, N and N+1.
Almost every individual fitted problem can still be finite.
A finite Monte Carlo mean can be dominated by a rare draw.
### Teaching notes
There is no contradiction between almost-sure matrix invertibility and an infinite expectation of its inverse. A positive random variable can be finite on every sampled realization yet have a tail so heavy that its mean diverges. Near a square Gaussian matrix, very small singular values occur often enough to destroy the inverse moment. At P=N−1 and N+1 the residual chi-square has only two degrees of freedom, which is already insufficient. At P=N the problem is more singular in the moment sense. Noisy Monte Carlo means are therefore unstable at these points. Report medians, quantiles and seed counts alongside means, and avoid treating a gigantic mean as a precisely estimated population quantity.

## S034 · The proportional asymptotic limit
### On the slide
γ = P/N stays fixed as N,P grow.
γ < 1: excess risk → σ²γ/(1−γ)
γ > 1: excess risk → τ²(1−1/γ) + σ²/(γ−1)
The limit excludes γ=1.
### Teaching notes
Divide the finite denominators by N and let the 1/N corrections vanish. This is proportional asymptotics, distinct from classical asymptotics where P stays fixed while N grows. In the classical regime γ tends to zero and estimation risk disappears. In the proportional regime estimation risk can remain positive forever. A large P/N is therefore not automatically benign in the consistency sense. The formula explains a spike near one and declining noise contribution beyond one, but the bias component converges toward τ² as γ becomes huge. Claims about the limit depend on how the signal norm and covariance scale while dimensions grow.

## S035 · Why the second descent need not continue forever
### On the slide
For γ>1: R′(γ) = τ²/γ² − σ²/(γ−1)².
If τ>σ, the minimum occurs at γ★=τ/(τ−σ).
For larger γ, lost signal can dominate noise reduction.
A falling post-interpolation segment does not imply monotone benefit.
### Teaching notes
Here τ and σ are standard deviations, not their squares. Differentiate the asymptotic excess risk directly. Setting the derivative to zero gives τ/γ=σ/(γ−1), hence the displayed solution when τ>σ. Before that point the noise decrease dominates; afterward the increasing signal loss dominates. If τ≤σ, the derivative stays negative and the curve approaches its large-γ limit from above. This calculation assumes the correctly specified isotropic family with fixed signal energy. A nested approximation problem can have additional bias reduction as features enter, so it can behave differently. The phrase “double descent” labels a pattern, not an optimization rule to choose the largest model.

## S036 · Where the first descent comes from
### On the slide
A fixed full DGP can contain omitted predictive coordinates.
Small P creates approximation bias.
Adding informative coordinates can reduce that bias.
After enough features enter, noise fitting creates the interpolation peak.
### Teaching notes
Suppose the ambient DGP has 256 coordinates and true signal in the first 16. Fit only the first P coordinates. For P<16, omitted signal acts as additional unpredictable variation for the fitted model and produces approximation error. When P reaches 16, the correct signal span becomes available. Increasing toward N then raises variance. Beyond N the minimum-norm noise term can decline. This nested design holds the economic truth fixed while changing the approximation class. By contrast, generating a new correctly specified DGP for every P can confound dimension with a changed true problem. Our synthetic A1 uses a fixed ambient DGP and nested prefixes. Some other spectrum experiments compare controlled matched DGP families and are labeled accordingly.

## S037 · Interpolation and benign overfitting
### On the slide
Interpolation: zero training error when rank permits it.
Finite test risk: weaker than small excess risk.
Benign overfitting: interpolation with favorable excess risk.
Consistency requires excess risk to vanish along a specified sequence.
### Teaching notes
Different authors use “benign” with slightly different emphasis. We should state the risk benchmark explicitly. A model with total MSE 100 after a peak at 10,000 has improved dramatically but may still be unusable. A model approaching the noise floor is a much stronger finding. Consistency is asymptotic and requires a sequence of sample sizes, dimensions, covariances and signals. The historical study offers a finite collection of rolling forecasts, so it can show empirical comparative performance rather than prove consistency. Paper B particularly stresses that a descending branch and a noisy benchmark comparison should not be confused with evidence of useful incremental predictability.

# Part 5. Ridge, intercepts and effective complexity

## S038 · Ridge regression and normalization
### On the slide
minβ N⁻¹‖y−Xβ‖² + λ‖β‖²
β̂λ = (XᵀX + NλI)⁻¹Xᵀy
Sum-SSE convention uses penalty a = Nλ.
Comparing λ across software requires checking the objective.
### Teaching notes
Differentiate the objective. The first-order condition is XᵀXβ−Xᵀy+Nλβ=0 after multiplying by N/2. A positive λ makes the matrix positive definite even when X is rank deficient. Some texts define the objective as total SSE plus λ‖β‖² and display XᵀX+λI. Both are correct under their own conventions. Copying a paper's numerical penalty into a differently normalized solver changes the estimator, potentially by a factor N. In this project λ always refers to the mean-SSE convention unless explicitly marked otherwise. The estimator trades additional bias for lower sensitivity to noisy small-singular-value directions.

## S039 · Ridge as a spectral filter
### On the slide
β̂λ = Σⱼ [sⱼ/(sⱼ²+Nλ)] (uⱼᵀy)vⱼ
Training shrinkage hⱼ = sⱼ²/(sⱼ²+Nλ)
Small singular directions receive more shrinkage.
As λ decreases to zero, β̂λ approaches X†y.
### Teaching notes
Insert the SVD into the ridge normal equations. Orthogonality diagonalizes the problem and reduces each direction to a scalar division. Compare ridge's multiplier s/(s²+a) with the ridgeless multiplier 1/s. Their ratio is s²/(s²+a). For s² much larger than a, the estimator nearly preserves the direction. For s² much smaller than a, it nearly suppresses it. For example, at a=1, eigenvalues 100 and 0.01 receive shrinkage approximately 0.9901 and 0.0099. Ridge therefore protects against noise amplification near interpolation. The zero-penalty limit sets true null-space coefficients to zero, selecting the minimum-norm solution rather than an arbitrary interpolator.

## S040 · A finite spectral bias–variance calculation
### On the slide
Let θⱼ = vⱼᵀβ★ and a=Nλ.
Direction j contributes
a²θⱼ²/(sⱼ²+a)² + σ²sⱼ²/(sⱼ²+a)²
to isotropic test excess risk, conditional on X.
### Teaching notes
Project y onto uⱼ. The signal component is sⱼθⱼ and the noise component ηⱼ=uⱼᵀε has variance σ². Ridge estimates θ by [sⱼ²/(sⱼ²+a)]θⱼ+[sⱼ/(sⱼ²+a)]ηⱼ. Subtract θⱼ, square and average over noise. The mean-zero cross term vanishes, yielding the displayed bias and variance. True signal in the null space contributes its full squared norm because ridge never estimates it. This expression shows exactly why zero ridge need not be optimal: a positive a increases bias but reduces variance, particularly where sⱼ is small. Under nonisotropic test covariance, off-diagonal relationships with V can matter, so the simple sum uses the isotropic test metric.

## S041 · An oracle ridge penalty under an isotropic signal prior
### On the slide
Assume E[β★β★ᵀ] = (τ²/P)I independently of X.
Expected directional risk is [(τ²/P)a² + σ²sⱼ²]/(sⱼ²+a)².
Its derivative changes sign at a★=Pσ²/τ².
Thus λ★=(P/N)σ²/τ² under these assumptions.
### Teaching notes
Average the previous bias term over the isotropic coefficient prior, which gives Eθⱼ²=τ²/P. Differentiation yields 2sⱼ²[(τ²/P)a−σ²]/(sⱼ²+a)³. Every nonzero singular direction therefore has the same optimum a★. Null-space risk does not depend on a. This is a finite conditional Bayes-risk calculation, not an estimate we can compute from historical returns without knowing signal and noise strengths. It explains why Paper A's oracle penalty is proportional to dimension ratio and inverse signal strength when noise is normalized to one. If τ²=0, the optimum is the strong-shrinkage limit. If signal aligns with particular eigendirections, the common optimum need not survive.

## S042 · Unpenalized intercept by centering
### On the slide
minₐ,β N⁻¹‖y−a 1−Xβ‖² + λ‖β‖²
â = ȳ − x̄ᵀβ̂
Xc = X−1x̄ᵀ, yc = y−ȳ1
ŷ_new = ȳ + (x_new−x̄)ᵀβ̂λ,c
### Teaching notes
Differentiate in a. The residuals must sum to zero, giving a=ȳ−x̄ᵀβ. Substitute this into the loss, which becomes ridge regression of yc on Xc. This algebra explains the restored-mean prediction formula. Every mean must come from the current training window. Centering the full historical series borrows future information. A constant column included among penalized coefficients does not produce the same estimator, because its coefficient also shrinks. The unpenalized intercept separates estimation of the average return from estimation of predictor-dependent deviations. In a short window, that estimated mean is noisy, but it remains a much fairer benchmark than forcing a positive-mean outcome toward zero.

## S043 · Strong shrinkage and the historical average
### On the slide
λ → ∞ makes slope coefficients approach zero.
With an unpenalized intercept: ŷ_new → ȳ_train.
Without an intercept: ŷ_new → 0.
The limit depends on the baseline specification.
### Teaching notes
The spectral multiplier s/(s²+Nλ) tends to zero in every fitted direction. With a restored intercept, the remaining forecast is the training mean. This is exactly the rolling historical-average predictor if both use the same transformed target and training window. Without an intercept, the model instead converges to the zero-return forecast. These baselines can differ materially when the equity premium has a positive mean. Strong ridge can therefore look predictive relative to zero while adding almost nothing beyond an estimated mean. Forecast similarity is diagnostic, but correlation alone is insufficient: two forecasts can have correlation one and differ in scale, level, loss or trading costs.

## S044 · Historical average risk under a zero-slope null
### On the slide
y = μ + ε, with IID noise variance σ².
Oracle forecast μ has MSE σ².
Training mean ȳ_N has MSE σ²(1+1/N).
No predictor signal does not imply μ=0.
### Teaching notes
A fresh y_new and the training mean are independent under IID sampling. Their difference is ε_new−ε̄_train. Both have mean zero, so its variance is σ²+σ²/N. The additional term is the cost of estimating the mean from N observations. At N=12, it is about 8.33% of the noise variance. A zero forecast has MSE σ²+μ², so it can be worse than the historical average even with no conditional predictability. Under serial dependence, Var(ε̄) includes covariance terms and the simple 1/N expression changes. This example is central to Paper B's critique and prevents confusing “zero slope” with “zero expected excess return.”

## S045 · Primal and dual ridge
### On the slide
(XᵀX+aI)⁻¹Xᵀ = Xᵀ(XXᵀ+aI)⁻¹
Primal system has size P×P.
Dual system has size N×N.
For P≫N, the dual avoids a huge coefficient-space matrix.
### Teaching notes
Observe that (XᵀX+aI)Xᵀ=Xᵀ(XXᵀ+aI). For a>0 both square matrices are invertible. Multiply on the appropriate sides to obtain the identity. The SVD gives the same proof direction by direction. At N=12,P=12,000, a float 64 design occupies about 1.152 MB, while a dense P×P matrix alone occupies about 1.152 GB. These are matrix-size calculations, not measured peak RAM. Decomposing X once also permits evaluating a penalty path by changing scalar filters. Numerical stability still requires careful handling of rank deficiency and centering. The project verifies primal, dual and SVD predictions against each other.

## S046 · Effective degrees of freedom
### On the slide
ŷ = Hλy for fixed X and fixed λ.
Hλ = X(XᵀX+NλI)⁻¹Xᵀ
df_slopes = tr(Hλ) = Σⱼ sⱼ²/(sⱼ²+Nλ)
EDF measures fitted-value sensitivity to labels.
### Teaching notes
For a linear smoother, the derivative of fitted value i with respect to label i is H_ii. Summing these sensitivities gives the trace. Use the SVD to write H=U diag(hⱼ)Uᵀ, whose trace is the sum of hⱼ by cyclic invariance. Unregularized full-rank OLS has one unit per fitted independent direction. Ridge gives fractional contributions. This EDF does not count the entire uncertainty introduced by searching over λ or feature maps, because those choices can depend on labels. It is still more informative than raw P about how strongly a fixed fitted smoother adapts to data. Report the definition when comparing papers or software.

## S047 · Intercept-aware EDF and rank limits
### On the slide
H_total = 11ᵀ/N + Hλ,c
df_total = 1 + Σⱼ sⱼ,c²/(sⱼ,c²+Nλ)
rank(Xc) ≤ N−1, so df_total ≤ N.
Strong shrinkage makes total EDF approach one.
### Teaching notes
The centered fitted component has zero sample mean, so its range is orthogonal to the constant vector. The intercept projection contributes trace one independently. At λ=0, total EDF is 1+rank(Xc), which equals N if centered slopes span all N−1 nonconstant fitted-value directions. It is not generally P+1 in a wide or rank-deficient model. For N=12, even 12,000 columns cannot produce fixed-smoother total EDF above 12. An observed EDF of about 1.000011 means almost all label sensitivity comes from estimating the mean, although feature geometry may still affect tiny deviations. Paper B's source helper counts slope EDF, so we explicitly add the intercept when reporting total EDF.

## S048 · Feature scaling changes the penalty
### On the slide
Replace X by cX and coefficients by β′=β/c.
The same prediction receives penalty λ‖β‖²/c².
To preserve the original estimator, use λ′=c²λ on cX.
Unequal column scaling changes minimum-norm geometry too.
### Teaching notes
Substitute θ=cβ′ into the transformed objective. The loss becomes the original loss in θ and the penalty becomes (λ′/c²)‖θ‖². Therefore holding the numerical penalty fixed while increasing feature scale weakens effective shrinkage. Global scaling leaves ridgeless fitted predictions invariant when the minimum-norm solution rescales uniformly, but scaling individual columns unequally changes which coefficient allocation has the smallest norm. The project uses training-window standardization and documents whether a global RFF normalization is present. A theory-normalized feature map and an empirical standardized map can be related, but their nominal λ values are not comparable without this calculation.

## S049 · Matched EDF is a useful incomplete control
### On the slide
Choose λ separately for each P to target the same EDF.
This controls one dimension of fitted sensitivity.
The eigenvectors and individual shrinkage factors can still differ.
Equal trace does not imply equal forecasts or risk.
### Teaching notes
Two 2×2 smoothers can both have trace one: diag(1,0) and diag(0.5,0.5). The first preserves one direction completely and ignores another, while the second partially fits both. They respond differently to the same signal and noise despite identical EDF. Changing P also changes random-feature kernel approximation and training-feature geometry. Matched-EDF experiments therefore test whether nominal feature-count effects survive after controlling a meaningful sensitivity summary. They do not isolate a unique causal notion of “complexity” or make all other aspects equal. Our results use this control as a mechanism probe and avoid claiming that EDF alone determines performance.

# Part 6. Generalization theory and benign spectra

## S050 · Norm control and generalization
### On the slide
For F_B={x↦βᵀx : ‖β‖≤B}, empirical Rademacher complexity is
R̂_N(F_B) = (B/N) E_η‖Σᵢηᵢxᵢ‖.
It is at most (B/N)√(Σᵢ‖xᵢ‖²).
Dimension enters through geometry and scale.
### Teaching notes
Rademacher signs ηᵢ are independent equally likely ±1 variables. Start with Eη sup_‖β‖≤B N⁻¹Σηᵢβᵀxᵢ. The supremum of an inner product over a radius-B Euclidean ball is B times the norm of its other argument, by Cauchy–Schwarz with equality in that direction. Jensen's inequality bounds E‖Z‖ by √E‖Z‖². Cross terms Eηᵢηⱼ vanish for i≠j, leaving Σ‖xᵢ‖². Averaging over inputs gives a bound of order B√(trΣ/N), with an appropriate mean-zero or second-moment formulation. This derivation explains why parameter count alone misses norm and scaling. It does not prove a useful squared-loss bound without additional assumptions.

## S051 · Why a capacity bound may be loose
### On the slide
Squared loss is unbounded and not globally Lipschitz.
Risk bounds need boundedness, truncation or tail assumptions.
An interpolator can have a large global norm bound.
Distribution-specific spectral analysis can be sharper.
### Teaching notes
Contraction arguments turn function-class complexity into loss complexity when the loss is Lipschitz over the relevant range. For squared loss, the derivative 2(f−y) has no global bound. One must control predictions and outcomes or use a more careful tail/localization argument. A worst-case norm class includes many functions the learning algorithm never selects, and can ignore favorable covariance geometry. Therefore a loose bound does not prove poor generalization. Conversely, observing low training error does not make a loose bound disappear. Benign-overfitting theory analyzes specific estimators and distributions to obtain sharper bias and variance descriptions. Financial dependence and heavy tails introduce further gaps between simple classroom bounds and our application.

## S052 · Covariance eigenvalues and signal alignment
### On the slide
Σ = Q diag(μ₁,μ₂,…)Qᵀ, with μ₁≥μ₂≥…≥0.
Prediction error weights direction j by μⱼ.
Signal concentrated in learnable head directions can be favorable.
Noise can spread across many weak tail directions.
### Teaching notes
Anisotropic covariance has unequal variance across directions. A useful mental picture is a few stable broad directions carrying signal plus a large collection of individually weak directions that can absorb label noise. The training interpolator may use that tail without producing much error at a new input. But rapid eigenvalue decay alone does not guarantee this behavior. An excessively thin tail can force huge coefficients, and important signal hidden in weak directions may be difficult to recover. Our synthetic spectrum and alignment experiments change these ingredients separately. Their results demonstrate the interaction, not a universal ranking that one spectral decay is always best.

## S053 · Tail effective ranks
### On the slide
r_k = (Σⱼ₌ₖ₊₁∞ μⱼ)/μₖ₊₁
R_k = (Σⱼ₌ₖ₊₁∞ μⱼ)²/(Σⱼ₌ₖ₊₁∞ μⱼ²)
k★ is the first k with r_k sufficiently larger than N.
A broad tail can distribute interpolation noise.
### Teaching notes
These are the effective-rank quantities used in Bartlett and coauthors' theory. The first compares total tail variance with its largest eigenvalue. The second counts how evenly variance spreads through the tail. If m tail eigenvalues are equal, both ranks equal m. If one eigenvalue dominates, R_k is close to one even if many tiny directions exist. Thus nominal dimension does not measure a tail's ability to dilute noise. The cutoff k★ separates a head requiring direct estimation from a broad tail that can support interpolation. Exact constants and high-probability conditions belong to the theorem, so the displayed intuition should not be mistaken for a complete proof. Source: [BO].

## S054 · A sufficient benign-overfitting regime
### On the slide
Under the source's design, moment and noise assumptions:
r₀/N → 0, k★/N → 0 and N/R_k★ → 0
are sufficient ingredients for vanishing excess risk.
These are sufficient conditions, not universal necessities.
### Teaching notes
This summary uses bounded signal/noise scales and a normalized covariance operator norm. The theorem requires more than an eigenvalue sequence: IID observations, appropriate sub-Gaussian structure with independent standardized coordinates in the covariance eigenbasis, conditional noise control and span/nondegeneracy conditions matter. Its variance contribution has a schematic scale σ²[k★/N+N/R_k★], with confidence factors, while bias involves covariance scale, signal norm and concentration terms. A large weak tail helps the second term only if a small head and favorable bias coexist. The theorem is a result from [BO], not something we independently prove here. RFF columns share the same low-dimensional input and need not satisfy its coordinate-independence assumptions.

## S055 · Fixed γ is not automatically consistency
### On the slide
In isotropic regression at fixed γ>1,
noise excess risk tends to σ²/(γ−1).
This remains positive when γ stays finite.
Vanishing excess risk needs a more favorable sequence or structure.
### Teaching notes
The exact isotropic calculation provides a useful counterweight to casual claims of benign behavior. At γ=2 and fixed nonzero σ², the limiting variance term is σ², not zero. With nonzero signal there is also projection bias. Letting γ grow can reduce the variance but increase lost signal under the same isotropic signal model. Favorable anisotropy, alignment, decreasing noise, or another carefully specified regime is needed for consistency. This is why we distinguish “risk improved after the peak” from “the estimator reaches the oracle.” Paper A and general benign-overfitting papers study particular asymptotic structures. Their conclusions must be tied to those structures before application to a persistent monthly financial series.


## S056 · A head-and-tail effective-rank example
### On the slide
Suppose one strong eigenvalue is 1 and m tail eigenvalues equalδ.
After removing the head, r₁=R₁=m.
Then the variance terms resemble 1/N+N/m.
A very broad weak tail can make fitted-noise cost small.
### Teaching notes
This is an illustrative sequence, not a full theorem by itself. Take m=N² and δ=N⁻³ᐟ². Total tail variance is mδ=√N, so r₀=1+√N and r₀/N tends to zero. For a sufficiently large fixed threshold b, r₀<bN eventually while r₁=m≥bN, giving k★=1. Then k★/N=1/N and N/R₁=1/N both vanish. With bounded signal norm, a strong signal in the first direction, appropriate independent sub-Gaussian coordinates and the remaining assumptions of [BO], the displayed sufficient spectral conditions are compatible. Trace can grow while operator norm remains 1. This explicit example shows how a learnable head and many individually weak directions can coexist. It also shows why covariance sequences must be specified, not merely described as decaying.

## S057 · Dependence and effective information
### On the slide
For stationary scalar observations with varianceγ₀,
Var(ȳ)=γ₀/N+2N⁻²Σₖ₌₁ᴺ⁻¹(N−k)γₖ.
Positive autocorrelation increases mean-estimation uncertainty.
One heuristic is N_eff≈N/[1+2Σₖρₖ].
### Teaching notes
The variance identity follows by expanding the double covariance sum. The effective-sample-size expression replaces finite-sample weights by their large-N limits when autocorrelations are summable and the approximation is appropriate. It is a scalar mean-estimation heuristic, not a universal replacement for N in high-dimensional learning theorems. Different features, losses and regimes can have different dependence. Strong persistence can make a 12-month sample much less informative than 12 independent observations, while negative autocorrelation can reduce variance for some means. For a nonstationary process, even the stable autocorrelation formula may fail. That is why our project combines chronology, block inference and regime stress tests rather than inserting one arbitrary adjusted sample size everywhere.

## S058 · Translating theory to financial random features
### On the slide
Random features share the same low-dimensional input G.
Their coordinates need not satisfy independent-coordinate assumptions.
Historical predictors are persistent and potentially revised.
The theory suggests mechanisms that the experiment must test.
### Teaching notes
A random Fourier map creates many correlated nonlinear functions of 15 inputs. It does not manufacture 12,000 independent sources of economic information. The benign-overfitting theorems for independent sub-Gaussian coordinates in an eigenbasis therefore do not apply automatically. Paper A uses its own random-matrix assumptions, which also require careful interpretation for time series. We use the theory to motivate diagnostics: singular values, coefficient norms, EDF, signal-alignment simulations and benchmark comparisons. Historical evidence remains an empirical test of a procedure. It cannot verify every abstract assumption simply because a curve resembles a theoretical diagram.

# Part 7. Nonlinear prediction through random Fourier features

## S059 · Linear coefficients can produce a nonlinear function
### On the slide
G ∈ ℝ¹⁵ is the original information vector.
x = φ(G) ∈ ℝᴾ is a nonlinear feature map.
f̂(G) = a + φ(G)ᵀβ̂ is linear in β̂.
It can be highly nonlinear in G.
### Teaching notes
For a single predictor g, the model β₁g+β₂g² is linear regression in coefficients but a quadratic function of g. Random Fourier regression similarly uses sine and cosine transformations. This distinction explains how we can study nonlinear prediction using exact ridge algebra. Adding transformations expands the approximation class without adding new raw observations or new original variables. It may help if the conditional mean contains nonlinear relationships, such as a valuation effect that changes sign across states. It may hurt if those transformations mainly fit noise. Kernel methods formalize which nonlinear functions the feature map makes easy or difficult to represent.

## S060 · Kernel similarity
### On the slide
k(g,g′) = φ(g)ᵀφ(g′)
A positive semidefinite kernel defines a valid Gram matrix.
The Gaussian kernel is exp(−‖g−g′‖²/(2ℓ²)).
Length scale ℓ determines how rapidly similarity decays.
### Teaching notes
A kernel measures similarity through an inner product in a possibly infinite-dimensional feature space. Positive semidefinite means cᵀKc≥0 for every coefficient vector c and every finite set of inputs. For a Gaussian kernel, inputs close relative to ℓ have high similarity, while distant inputs have low similarity. If ℓ is very large, many inputs look alike and the model tends toward smooth, almost constant behavior. If ℓ is very small, the Gram matrix can approach an identity matrix on distinct observations, enabling local memorization but making extrapolation difficult. Predictor scaling changes distances and therefore changes the meaning of ℓ.

## S061 · Bochner's theorem and frequencies
### On the slide
A continuous shift-invariant PSD kernel has representation
k(g−g′) = E_ω[exp(iωᵀ(g−g′))]
for a normalized spectral probability distribution.
Real symmetric kernels use the cosine expectation.
### Teaching notes
This statement assumes a real-valued continuous positive-definite shift-invariant kernel normalized to k(0)=1. Bochner's theorem expresses it as the Fourier transform of a nonnegative finite measure. Normalization makes that measure a probability distribution. For a real symmetric kernel, positive and negative frequencies pair so the imaginary sine terms cancel. This is why sampling frequencies can approximate a kernel. We are stating the representation theorem rather than proving the full harmonic-analysis result. The subsequent cosine feature identity and Monte Carlo approximation follow directly and are derived here. Source: [RF], which uses this representation to make kernel learning computationally scalable.

## S062 · The Gaussian Fourier transform
### On the slide
ω ∼ N(0,ℓ⁻²I)
E[exp(iωᵀδ)] = exp(−‖δ‖²/(2ℓ²))
δ = g−g′
The Gaussian spectral distribution produces the Gaussian kernel.
### Teaching notes
In one dimension, let Z∼N(0,v). Its characteristic function is exp(−vt²/2), which follows from the Gaussian integral or by differentiating the integral and solving its first-order differential equation. Independent frequency coordinates make the multidimensional expectation a product: ∏ⱼexp(−δⱼ²/(2ℓ²)). Multiplying exponentials sums the squared distances. A bandwidth multiplier b in projections ω=bz with z∼N(0,I) corresponds to ℓ=1/b. Thus increasing b makes the kernel more local. The empirical feature standardization in our financial protocol modifies the simple raw-kernel interpretation, so b should be viewed as a map parameter whose effects we measure rather than a universal smoothness scale after preprocessing.

## S063 · Paired sine and cosine features
### On the slide
Use m independent frequencies and P=2m columns.
φ(g) = m⁻¹ᐟ²[cos(ω₁ᵀg), sin(ω₁ᵀg), …]
φ(g)ᵀφ(g′) = m⁻¹Σⱼcos(ωⱼᵀ(g−g′))
The identity follows from cos(a−b)=cos a cos b+sin a sin b.
### Teaching notes
Each frequency contributes a sine/cosine pair. Their squared norm at any input sums to one before normalization, so the normalized full map has squared norm one. Averaging the pairwise inner products approximates the kernel expectation from Bochner's theorem. An alternative uses √(2/m)cos(ωᵀg+b) with uniform random phases. Both are unbiased constructions under their respective conventions, but they count columns differently. The project follows the papers' paired construction and records the actual even column count. Some source grids contain odd nominal P values that become 2 floor(P/2) actual columns. Always compute γ from actual fitted columns.

## S064 · What adding random features guarantees
### On the slide
For fixed g,g′, each cosine summand lies in [−1,1].
Pr(|k_P−k|>ε) ≤ 2 exp(−mε²/2).
More features reduce pointwise Monte Carlo kernel error.
This alone does not guarantee lower prediction risk.
### Teaching notes
Apply Hoeffding's inequality to the mean of m independent bounded cosine terms, whose range length is two. For finitely many pairs, a union bound can control all of them, paying a logarithmic factor. Uniform approximation over a continuous input domain requires additional geometric assumptions and analysis. More importantly, kernel approximation error and statistical estimation error are different. Better approximating a poorly chosen kernel does not create predictive information, and weak regularization can still fit label noise. Feature dimension changes approximation quality, sample geometry and the effective regularization when scaling conventions change. This is why increasing P does not have a single universal consequence.

## S065 · Kernel ridge and the dual prediction rule
### On the slide
K = XXᵀ and k_new = Xx_new.
ŷ_new = k_newᵀ(K+NλI)⁻¹y
A finite feature map approximates kernel ridge.
An intercept requires consistent training and test centering.
### Teaching notes
Substitute the dual ridge coefficient β=Xᵀ(K+NλI)⁻¹y into x_newᵀβ. The vector k_new contains inner products between the new feature vector and each training feature vector. As random-feature approximation improves, this resembles kernel ridge under suitable fixed-kernel and scaling conditions. With an intercept, use centered features and centered labels plus the restored training mean. Merely centering the training Gram matrix without adjusting the new-point kernel vector is inconsistent. Large P can therefore approximate a stable kernel estimator even though nominal coefficients grow. Whether that kernel estimator is useful still depends on signal, bandwidth, regularization and the data distribution.

## S066 · Fixed random features and neural networks
### On the slide
The first-layer frequencies are sampled and then fixed.
Only output coefficients are learned by ridge regression.
A trained neural network also adapts its representation.
Our evidence concerns this fixed-feature estimator family.
### Teaching notes
You can view the RFF model as a two-layer network with sine/cosine hidden activations and fixed random hidden weights. This gives a useful architectural analogy. A fully trained network updates hidden weights using labels and can learn entirely different representations. Its optimization, implicit bias and effective capacity can differ substantially. Therefore our results do not establish that deep learning generally helps or fails in equity prediction. We chose fixed features because the estimator is mathematically transparent, computationally tractable and directly comparable with the papers. A trained-network extension would require separate architecture choices, tuning budgets, validation and uncertainty analysis.

# Part 8. Paper A in detail

## S067 · Random-matrix resolvents
### On the slide
C=XᵀX/N and Q(z)=(C+zI)⁻¹ for z>0.
m_P(z)=P⁻¹tr Q(z)=P⁻¹Σⱼ1/(μⱼ+z).
Ridge risk and EDF can be written using these spectral traces.
For example, df_slopes/P=1−z m_P(z).
### Teaching notes
This identity includes all P sample-covariance eigenvalues, including zeros. Each EDF contribution is μ/(μ+z)=1−z/(μ+z). Summing proves the formula. A resolvent is simply an inverse of a shifted matrix; positive z makes the shift invertible even with null directions. Differentiating gives m_P′(z)=−P⁻¹Σ1/(μ+z)², so traces appearing in squared bias and variance can also be expressed through the transform and its derivative. Paper A uses related resolvent limits to turn random finite-sample quantities into deterministic asymptotic formulas. The difficult step is proving convergence under its assumptions. The algebraic trace identities here do not supply that probability proof. Sources: [A],[H].

## S068 · The spectrum near interpolation
### On the slide
For an IID isotropic design with P/N→γ,
a limiting covariance spectrum has edges(1−√γ)² and(1+√γ)².
Atγ=1 the lower edge reaches zero.
Forγ>1, coefficient-space covariance also has a zero-eigenvalue atom.
### Teaching notes
This is the Marchenko–Pastur spectral picture under its appropriate IID moment assumptions, stated as intuition rather than a full theorem proof. For γ<1 the limiting nonzero spectrum stays away from zero except as γ approaches one. Near one, inverse spectral weights become dangerous. For γ>1, XᵀX/N has P−N exact null directions; the pseudoinverse ignores those zeros but must still invert the nonzero spectrum. Farther beyond interpolation the nonzero spectral gap can improve. Ridge shifts all denominators by z and avoids the same singular behavior. Persistent nonlinear financial features need not have this exact spectrum. The plot-free spectral statement explains why the interpolation location matters in the Gaussian example and why spectral diagnostics are preferable to nominal P alone. Source: [H].

## S069 · Paper A's question and contribution
### On the slide
[A] asks whether many fitted signals can improve return prediction.
It separates the underlying information set G from nonlinear signals S.
Its theory studies proportional high-dimensional estimation.
Its empirical study concerns aggregate US market timing.
### Teaching notes
The surprise is that a short estimation window can support an enormous nonlinear feature set when shrinkage and feature geometry work favorably. The paper does not claim to observe 12,000 independent economic variables. It expands nonlinear transformations of a relatively small information set. Its theoretical contribution derives prediction and portfolio quantities in high-dimensional limits, including misspecified models that observe only part of a larger signal system. Its empirical contribution reports gains as random-feature complexity increases. The correct reading is conditional: theorem assumptions and empirical protocol matter. We examine both, rather than reducing the paper to the slogan that larger models always win. Source: [A], model sections and empirical section.

## S070 · Paper A's correctly specified model
### On the slide
Rₜ₊₁ = Sₜᵀβ★ + εₜ₊₁
Sₜ = Ψ¹ᐟ²Xₜ and P/T → c.
Signal coefficients have an isotropic random-effects distribution.
Noise variance is normalized in the theoretical model.
### Teaching notes
The original information vector G feeds a signal vector S containing nonlinear transformations. Ψ describes signal covariance and X is the standardized random vector in the theoretical setup. An isotropic coefficient prior allocates average signal energy evenly across coordinates before the covariance weights them. Draw the coefficient vector first, then generate responses conditional on it. Do not describe coefficients as independent of the returns they generate. The paper assumes specific time-index independence, moment conditions and spectral convergence needed for random-matrix limits. Those assumptions are more restrictive than merely saying observations have finite variance. In empirical financial data, persistent predictors make the gap between theoretical design and observed application important.

## S071 · Paper A's misspecified information set
### On the slide
Partition S = (S₁,S₂).
The fitted model observes P₁ signals from a full P-signal system.
q=P₁/P measures the observed fraction and P₁/T=cq.
Omitted signal contributes forecast error.
### Teaching notes
This setup formalizes approximation error as incomplete observation of a richer predictive system. Increasing q supplies additional signal directions. It differs from increasing P in a newly generated correctly specified model at each dimension. The covariance partition Ψ₁₁, Ψ₁₂, Ψ₂₁, Ψ₂₂ determines whether omitted signals correlate with observed ones. Omitted terms are not automatically independent noise: cross-block dependence matters. The paper introduces assumptions under which those interactions simplify asymptotically. In our synthetic nested-prefix experiment the same conceptual issue appears transparently because we know which omitted coordinates carry signal. In historical RFF regression, we do not observe the full true signal system or its coefficients.

## S072 · Paper A's monotonicity theorem
### On the slide
Under its misspecification and spectral assumptions, [A] Theorem 1
makes optimally shrunk OOS R² and timing performance
increase, with diminishing gains, as q increases.
The result concerns oracle shrinkage and the specified model sequence.
### Teaching notes
The journal theorem on page 484 assumes, among other conditions, sufficiently mixed signal spectra whose limiting distribution behaves appropriately with q and small cross-block covariance in the required trace sense, tr(Ψ₁₂Ψ₂₁)=o(P). Earlier assumptions include independent time-index design structure, finite higher moments, bounded covariance and proportional limits. These conditions allow the paper to derive deterministic risk and portfolio limits and prove their comparative statics. We explain the mechanism and the theorem statement, but do not reproduce the full resolvent proof. The conclusion does not apply automatically to arbitrary added features, correlated duplicates, a fixed poorly chosen λ or a tiny noisy validation window. Source: [A], assumptions and Theorem 1.

## S073 · Oracle shrinkage and omitted-signal noise
### On the slide
Correct specification and normalized noise give z★=c/b★.
With omitted signals, the oracle penalty also reflects omitted signal energy.
A representative source expression is
z★=c[1+b★(ψ₁★(1)−qψ₁★(q))]/b★.
### Teaching notes
Here b★ is the paper's signal-strength parameter and ψ₁★ summarizes the relevant average covariance spectrum in its notation. The second expression comes from the paper's misspecification analysis under its cross-block conditions. The finite isotropic-prior derivation in the oracle-ridge lesson explains the basic proportionality: more fitted directions and more noise require more shrinkage, while stronger signal allows less. Omitted predictable components can behave like additional residual variance relative to the observed model, increasing the appropriate shrinkage. This does not tell us the empirical oracle value, because those population quantities are unknown. Cross-validation is an estimation procedure for choosing a penalty and can itself be noisy or mismatched to the theoretical oracle.

## S074 · R² and portfolio moments in Paper A
### On the slide
Let E=E[f̂y], L=E[f̂²] and M=E[y²].
MSE = M−2E+L.
Zero-benchmark R² = (2E−L)/M.
The timing strategy f̂y depends on different moments.
### Teaching notes
Expand (y−f̂)² and take expectations. Forecast risk balances both covariance with returns and forecast magnitude. The strategy's expected payoff is E[f̂y]=E. Its variance additionally depends on E[f̂²y²], which cannot generally be inferred from MSE alone. Under a jointly zero-mean Gaussian illustrative pair, Isserlis' identity gives E[f̂²y²]=LM+2E², so Var(f̂y)=LM+E². That identity requires the stated Gaussian setting and is not universal for learned financial forecasts. The paper derives appropriate moments under its own asymptotic structure. These equations explain why an empirical forecasting gain and an economic gain need separate evaluation.

## S075 · Centered and uncentered Sharpe conventions
### On the slide
Conventional Sharpe: S=E[q]/sd(q).
Paper A's theory uses S₀=E[q]/√E[q²].
S₀ = S/√(1+S²), so the orderings agree.
Empirical reported Sharpe uses centered standard deviation.
### Teaching notes
Since E[q²]=Var(q)+E[q]², divide numerator and denominator by sd(q) to obtain the mapping. Its derivative is positive for all real S, so maximizing either criterion over a fixed set of strategies gives the same ranking when variances are positive. They nevertheless have different numerical values. Paper A explicitly states its theoretical uncentered normalization and explains the equivalence in a footnote. We should not silently equate its theoretical formulas with the usual empirical Sharpe number. In the project, annualized empirical Sharpe uses sample centered standard deviation with an explicit convention. Source: [A], equation (5), footnote 17 and empirical performance conventions.

## S076 · Paper A's empirical design
### On the slide
15 original predictors and Gaussian paired random Fourier features.
Rolling windows of 12, 60 and 120 months.
Fitted dimensions reach 12,000, with 1,000 feature draws in the paper.
The main specification fits through the origin.
### Teaching notes
The protocol scales original predictors by expanding standard deviations without initial demeaning, uses frequency bandwidth 2, and divides each RFF column by its current training-window standard deviation. The return target divides monthly excess return by the RMS of the previous 12 returns. Its penalty grid spans powers from 10⁻³ to 10³ in the relevant mean-loss normalization. The main fits omit an unpenalized intercept. A source variant adds a penalized constant, which is not algebraically equivalent to a restored mean. The paper uses multiple aggregation conventions for different displays, so we record whether a number averages metrics or averages forecasts. These details are central to the subsequent critiques, not incidental implementation choices.

## S077 · What our favorable Paper A anchor establishes
### On the slide
N=12, P=12,000, no intercept, λ=1,000.
Paper A Table I: variance R² about 0.6%, gross Sharpe 0.47.
Our three-seed ensemble: variance R² 0.6129%, gross Sharpe 0.4711.
This is one close methodological reproduction.
### Teaching notes
The comparison is encouraging because the independently written pipeline produces values close to the paper's rounded table entry. It does not establish exact replication of the full feature grid, 1,000 feature draws or every source data vintage. Our current workbook differs from earlier historical data in multiple series, and aggregation details also differ across source displays. The variance R² here is 1−Var(y−f̂)/Var(y), not historical-average SSE R². That metric removes mean residual error, which matters when an intercept is absent. We therefore keep this anchor alongside benchmark-relative loss and net strategy comparisons. Sources: [A], Table I p.495, project reproduction outputs and docs/reproduction_results.md.

## S078 · What Paper A leaves for empirical testing
### On the slide
Unknown signal and noise prevent direct use of oracle tuning.
An intercept changes the strong-shrinkage benchmark.
Feature scaling changes the meaning of λ.
Net economic gains require exposure, cost and uncertainty analysis.
### Teaching notes
The positive finding motivates further tests rather than ending the investigation. The theorem supplies a conditional argument under a structured distribution. It does not eliminate parameter-estimation uncertainty or historical data revisions. A positive gross timing Sharpe can arise partly from a positive unconditional market premium and persistent long exposure. A model's practical advantage must therefore be measured relative to a properly specified mean forecast and simple linear alternatives on identical dates. We also need to distinguish gross standardized-target strategy performance from a feasible raw-return exposure rule. The project treats these as independent questions and runs experiments specifically designed to reveal which mechanism survives each comparison.

# Part 9. Papers B and C and the disagreement

## S079 · Paper B's central reassessment
### On the slide
[B] separates post-interpolation risk decline from useful predictability.
It restores an unpenalized intercept and compares with the rolling mean.
It studies effective dimension and strong ridge shrinkage.
Its empirical interpretation favors a zero-slope explanation.
### Teaching notes
Paper B asks whether the apparent benefit of enormous nonlinear models contains information beyond the historical average. Its model allows a nonzero intercept even when slope signal is absent. Under that null, an optimally shrunk slope estimate approaches zero, leaving the estimated mean. This can produce reasonable out-of-sample performance without predictor-dependent alpha. The paper's theoretical and empirical discussions should be separated: its asymptotic risk statements require assumptions, while its historical results concern one dataset and protocol. Its interpretation does not prove that all financial markets or all information sets lack predictable returns. We reviewed its full v 1 text and appendices, plus inspected its public code.

## S080 · Paper B's estimator and null model
### On the slide
y = a + Sβ + ε
Ridge penalizes β while leaving a unpenalized.
Null: β=0 with a potentially nonzero.
Strong shrinkage produces the trailing sample mean.
### Teaching notes
Center S and y within each training window, fit slopes, and restore the mean. This is the estimator derived in the unpenalized-intercept lesson. Under β=0, predictors cannot improve the population conditional mean, but estimating random slopes can add error. Ridge can suppress that error. Finite historical-average estimation remains noisy, especially at N=12, so its risk is above the known-mean oracle risk. A positive market-timing Sharpe can still arise because the sample-mean strategy holds a positive market exposure. The correct question is incremental performance beyond that strategy, not whether the nonlinear model has a positive absolute Sharpe. Source: [B], model and empirical sections.

## S081 · Paper B's actual empirical protocol
### On the slide
12,000 paired features and 100 random-feature seeds.
Mean restored after within-window centering.
Code validates on the last one of N training observations.
Forecasts average across seeds before ensemble evaluation.
### Teaching notes
The source uses a 100-point penalty grid from 10⁻⁹ to 10⁹. At each outer origin its empirical CV fits on the first N−1 observations and validates on the last one, then refits on all N. This is distinct from a theorem about leave-one-out or generalized CV. Our project uses a chronological last-third validation block rather than claiming exact source CV reproduction. The source's fixed-penalty grid and code's numerical standardization offset also differ from some manuscript expressions. Its table scripts include a multiplicative turnover charge that should not be confused with a purely gross equation. Code inspection is evidence about implementation, not proof that we executed its MATLAB tables. Source: docs/paper_b_notes.md and docs/source_audit.md.

## S082 · Ridge domination under a zero-signal model
### On the slide
If β★=0, fitted slopes add estimation noise.
Oracle ridge minimizes slope risk by sending λ to infinity.
With an intercept, the resulting forecast is the sample mean.
A falling ridgeless curve can still lose to that benchmark.
### Teaching notes
In the isotropic-prior formula, τ²=0 removes the shrinkage-bias cost, leaving variance that decreases as the penalty grows. Ridgeless regression may improve as P increases because its noise is spread across more coordinates, but it need not beat the zero-slope rule. The observed historical-average forecast still has mean-estimation risk, which is separate from slope-estimation risk. The logic establishes what should happen under a null; it does not show that historical data truly satisfy the null. To evaluate that interpretation, inspect paired forecast losses, correlations with the mean, EDF, controlled alpha and randomization diagnostics. Failure to reject an advantage does not prove exact equality.

## S083 · Scope of Paper B's CV theory
### On the slide
The theorem uses IID-style assumptions and proportional asymptotics.
Uniformity is over compact finite penalty intervals.
The empirical one-point holdout is a different procedure.
N=12 dependent monthly data require separate caution.
### Teaching notes
A compact interval [λ_min,λ_max] has finite endpoints and does not automatically include an optimizer that diverges to infinity. Extending uniform convergence to that boundary requires an additional argument. Likewise, asymptotic statements about leave-one-out or GCV do not immediately justify consistency of a one-observation chronological validation loss. That validation score is inherently noisy, especially with overlapping short windows and changing return distributions. This does not invalidate all use of CV. It limits the strength of the theorem one can invoke for a particular empirical protocol. We use chronological validation as a practical estimator and report sensitivity rather than describing it as an oracle. Source: [B], Appendix A and inspected code.

## S084 · Independent mathematical checks on Paper B
### On the slide
Centered total EDF is 1+rank(Xc) at zero penalty, bounded by N.
Standard isotropic overparameterized bias is τ²(1−1/γ).
Prediction risk includes irreducible noise.
The finite sample mean is not the known population mean.
### Teaching notes
These checks are important for a rigorous classroom discussion. A prose claim that ridgeless EDF always equals P+1 ignores rank limits in a wide centered design. A printed nonzero-signal expression in B appears inconsistent with the standard null-space bias term from [H]. Its zero-signal illustration is unaffected by that particular discrepancy because both bias expressions vanish at β=0. Risk conventions also differ across literature: some formulas concern error in the conditional mean and others concern error in the noisy outcome. Always add or remove the noise floor consistently. We identify specific limitations without treating a correctable expression as proof that every empirical conclusion fails.

## S085 · Paper C's evidence and access scope
### On the slide
[C] focuses on intercept and aggregation choices.
The author's October 2025 slides support the core critique.
The current March 2026 full paper remains unread because access failed.
Latest-version tables and complete proofs are not verified here.
### Teaching notes
The supplied Aalto full-paper link now returns 404 and the current SSRN full-text route returned 403. The author homepage links a later revision, but a record and abstract do not substitute for reading the full text. We therefore explain the documented methodological arguments using the publicly accessible author slides and earlier accessible extracts, and keep the limitation visible. We do not invent latest-version numerical findings or claim an exact replication of all C experiments. The mathematical intercept and aggregation arguments can be checked independently, and our code runs controlled variants of them. A later lawful full-text copy should be checked before preparing a final presentation that attributes detailed new claims to the March revision.

## S086 · The intercept critique as a conditional comparison
### On the slide
A no-intercept forecast family is anchored to zero.
The equity premium can have a positive conditional mean under β=0.
A restored mean supplies an economically meaningful baseline.
Penalizing a constant does not fully reproduce that baseline.
### Teaching notes
Imagine comparing a flexible model that approximates a constant through many nonlinear features with a small model forced through the origin. The large model may appear superior because it learns an average level, even without discovering useful time variation. This is a potential explanation, not a claim that no-intercept models are always illegitimate. The original specification can be a deliberate model restriction and remains worth reproducing. To identify the mechanism, compare it with an unpenalized intercept, a penalized constant, feature-only centering, and full restored centering. Our centering experiment demonstrates that these choices produce distinct forecasts despite superficially similar labels. Sources: [C] accessible slides, [B], project centering experiments.

## S087 · Forecast demeaning and information availability
### On the slide
Training-only centering is available at forecast time.
Full future OOS demeaning uses information unavailable then.
Restoring the training mean estimates an intercept.
Centering a response without restoring its mean changes the forecast target.
### Teaching notes
Suppose you fit demeaned y and centered X, then predict only x_cᵀβ. You have estimated deviations around the training mean but have omitted the level needed to predict y. Adding ȳ_train restores the original target. By contrast, subtracting the mean of all future evaluation returns or forecasts can make a retrospective diagnostic, but it is not the same as an implementable strategy decided at each origin. Such a diagnostic must be labeled and cannot silently enter a backtest. Demeaning is therefore not one universal operation. Its data window, objects and restoration rule determine the mathematical estimator and its economic meaning.

## S088 · Average Sharpe and ensemble Sharpe
### On the slide
Mean seed Sharpe: M⁻¹Σₘ S(qₘ).
Ensemble Sharpe: S(M⁻¹Σₘ qₘ).
Their denominators differ because covariance matters.
Both are valid estimands when labeled consistently.
### Teaching notes
With a common linear exposure rule, averaging forecasts averages strategy returns before costs and clipping. The variance of that average is M⁻²Σₘ,ₙCov(qₘ,qₙ). If seed-specific noise is imperfectly correlated, ensembling can reduce variance. Averaging already-computed Sharpe ratios cannot capture this effect because Sharpe is nonlinear. The choice is not automatically an infeasibility problem: an average individual performance describes a randomly selected model, while ensemble performance describes a traded combination. The problem arises when comparing different estimands without disclosure or giving one model an ensemble advantage that another lacks. With clipping or nonlinear costs, even “average forecast then trade” and “average separate strategies” can differ.

## S089 · A numerical aggregation illustration
### On the slide
Project N=120, P=600, CV, intercept included.
Mean per-seed paper-strategy Sharpe: 0.4848.
Sharpe after averaging forecasts: 0.5648.
The return history is identical in both summaries.
### Teaching notes
This difference comes from how forecasts combine, not from acquiring extra months of data. The three seed-specific strategies share systematic exposures but also differ through random-feature approximation and fitting noise. Averaging can reduce some of that variation. The example explains why paper tables and reproduction plots must record aggregation precisely. It does not make the ensemble's uncertainty disappear: all seeds still face the same market path, and three maps do not capture the full 1,000-draw distribution used in Paper A. The cited Sharpe here uses the project's gross standardized-target paper strategy, not the separate constrained raw-return strategy after transaction costs. Source: project aggregation results and docs/results.md.

## S090 · Comparison of the research claims
### On the slide
[A] establishes conditional theoretical gains and positive empirical examples.
[B] tests whether slopes add value beyond a restored mean.
[C] probes specification and aggregation sensitivity.
Our tests separate approximation, estimation and investment claims.
### Teaching notes
The papers overlap but do not always hold the same estimator, benchmark, risk definition or aggregation fixed. One cannot resolve the disagreement by comparing isolated headline numbers. First align the object: noisy-outcome MSE or model excess risk, zero benchmark or historical average, fixed λ or estimated λ, per-seed or ensemble performance, centered or uncentered Sharpe, gross or net payoff. Then ask what each theorem actually assumes and what each empirical table measures. Our controlled variants show that a favorable original-style anchor can coexist with weak incremental evidence after proper centering and benchmark controls. That is a conditional reconciliation rather than a universal verdict on complexity.

# Part 10. The financial data and forecasting pipeline

## S091 · Market excess returns
### On the slide
rₜ = R_market,ₜ − R_f,ₜ
Monthly CRSP market return includes dividends.
Monthly Rfree supplies the risk-free subtraction.
An annual Treasury-bill yield is a predictor, not the monthly subtraction.
### Teaching notes
An excess return is the payoff above the risk-free alternative over the same holding period. If the market earns 1% in a month and the risk-free asset earns 0.2%, the excess return is 0.8%. Subtracting an annualized 4% bill yield from a monthly return would mix periods and be wrong. Our target uses CRSP_SPvw minus Rfree in the inspected workbook. CRSP_SPvwx excludes dividends and would define a different outcome. The study forecasts the aggregate market premium. It does not rank individual stocks or establish a stock-selection alpha. Source: [D], workbook inspection and project data tests.

## S092 · The fifteen original predictors
### On the slide
Yield variables: dfy, lty, tms, tbl and dfr.
Valuation variables: dp, dy, ep, de and bm.
Other variables: inflation, stock variance, ltr, net issuance and lagged return.
Their transformations and timing define the information set.
### Teaching notes
The exact order is dfy, infl, svar, de, lty, tms, tbl, dfr, dp, dy, ltr, ep, bm, ntis and lagged excess return. Definitions include dfy=BAA−AAA, tms=lty−tbl and dfr=corpr−ltr. Valuation ratios use logs: dp=log(D12)−log(Index), ep=log(E12)−log(Index), de=log(D12)−log(E12), and dy uses the preceding index in its denominator. Therefore de=dp−ep exactly, and tms=lty−tbl exactly. The original linear design is rank deficient even before considering statistical correlations. This is one reason we implement pseudoinverse and ridge estimators carefully. A nonlinear transformation of redundant variables can still generate many distinct columns, but it adds transformations rather than new economic information.

## S093 · Data coverage and provenance
### On the slide
Official 2025 workbook: 1,860 monthly rows and 18 columns.
Main aligned sample: January 1930 to December 2020, 1,092 rows.
Raw workbook hash and download source are recorded.
Truncating updated data does not recreate an earlier vintage.
### Teaching notes
The raw workbook covers 1871–2025, but predictor availability, prior-return calculations and initialization reduce the usable study period. The project's SHA-256 hash begins 8d210b77 and the complete value is in its manifest. Comparing the updated workbook with B's stored data finds differences in book-to-market, net issuance, stock variance and some returns. These are material to exact replication. Beginning in 2022, the provider also changes sources for some bond variables. The data are official and carefully recorded, yet they are not reconstructed real-time vintages. Raw data and paper copies remain excluded from the public repository because access does not establish redistribution rights. Source: docs/source_audit.md and data/metadata/goyal_2025_manifest.json.

## S094 · Predictor scaling and standardized returns
### On the slide
Original predictors divide by expanding standard deviation.
σ̂ₜ = √[(1/12)Σⱼ₌₁¹² r²ₜ₋ⱼ]
Standardized target yₜ = rₜ/σ̂ₜ.
The current return never enters its own volatility denominator.
### Teaching notes
The RMS is a root mean square, not a demeaned sample standard deviation. It measures recent return magnitude and is available before rₜ realizes. The original predictor scaling starts after sufficient history, using at least 36 observations and no initial mean subtraction in the source-style protocol. Later RFF standardization uses only the current training window. Dividing returns by recent volatility changes both the forecast loss and the trading interpretation: a one-unit error during a volatile month receives a different raw-return meaning than the same standardized error in a quiet month. We retain raw returns, standardized targets and the volatility denominator so the practical exposure rule can be evaluated consistently.

## S095 · Timing, release lags and leakage
### On the slide
Target month u uses predictors from origin u−1.
Each training and validation transformation uses only its own past.
Inflation receives an additional-lag sensitivity check.
Current revised data do not establish point-in-time availability.
### Teaching notes
A predictor dated December can describe information measured in December but released in January. Merely shifting all columns by one index is not enough to guarantee tradability. The source-style inflation alignment uses the preceding month's inflation, while a strict implementation check adds another lag to acknowledge reporting delay. Other historical series can also be revised, so an updated workbook cannot fully establish what an investor knew at the original date. We test algebraic no-future boundaries in the code and report the remaining vintage limitations. Leakage is a procedural error where unavailable future information enters a forecast. Data revision risk is related but can remain even in chronologically correct code.

## S096 · One outer rolling forecast
### On the slide
At origin t, take the most recent N labeled observations.
Fit preprocessing, features and the estimator from that training window.
Predict the next target once.
Advance the origin by one month and repeat.
### Teaching notes
The random frequencies stay fixed over time within a seed, while training means, feature standard deviations, coefficients and penalty selection can update at each origin. A 12-month window gives the earliest OOS month in January 1931 under the aligned sample. The 60- and 120-month windows begin in January 1935 and January 1940. Predictions are stored with origin dates, target dates, seed and configuration so refitting can be audited. Re-estimating on a rolling window can adapt to change but discards older data. An expanding window reduces some estimation noise but may retain obsolete relationships. We compare these choices rather than assuming one is universally superior.

## S097 · Chronological inner validation
### On the slide
The project's CV holds out the final third of each outer training window.
Preprocessing is fitted again within that inner split.
Select λ by validation loss, then refit on all outer training data.
The future outer test month remains untouched.
### Teaching notes
A random shuffled split would mix later and earlier states and may overstate time-series performance. The chronological holdout respects temporal order, but at N=12 its validation block still contains only four months, so selected penalties can fluctuate substantially. Reusing outer training means or standard deviations inside validation can leak held-out information into the fitted model. We therefore refit those transformations in the inner training subset. Our grid is deliberately smaller than the source's 100-point CV grid, and the last-third rule differs from B's last-one rule. This is an independently implemented comparison, not exact source CV replication. Proper nesting prevents one form of leakage but cannot eliminate small-sample tuning uncertainty.

## S098 · Three out-of-sample R² definitions
### On the slide
Zero benchmark: 1−Σ(y−f̂)²/Σy².
Historical-average benchmark: 1−Σ(y−f̂)²/Σ(y−h)².
Variance form: 1−Var(y−f̂)/Var(y).
Different denominators and centering answer different questions.
### Teaching notes
The first measures improvement over predicting zero. The second measures improvement over a specified time-varying historical forecast h, which might use a rolling or expanding mean. The third removes the mean of residuals and targets before comparison, so a constant forecast shift leaves its numerator unchanged. A model can therefore have positive variance R² yet lose to a historical average in SSE. For example, if y has a positive mean, predicting zero and predicting its population mean yield the same residual variance but different MSE. Always report whether R² is a decimal or percent: 0.005 equals 0.5%, not 0.005%. The project labels each form and aligns comparison dates.

## S099 · Benchmark choices
### On the slide
Zero forecast diagnoses the effect of the average premium.
Rolling historical average matches the current N-month window.
Expanding historical average uses a longer information history.
Linear ridge tests whether nonlinear features add value.
### Teaching notes
A benchmark is part of the research question. Matching the window isolates nonlinear estimation relative to a similarly adaptive mean. Using an expanding mean supplies a stronger low-variance baseline when the average premium is sufficiently stable. A simple linear ridge can capture predictor relationships without the large nonlinear expansion. Comparing models on different evaluation dates introduces a further confound, so we also report common-period results. The project's favorable nonlinear numbers should be interpreted alongside these alternatives. A model can beat a noisy rolling mean but lose to an expanding mean, which suggests the apparent gain may reflect benchmark estimation noise rather than a richer conditional-mean discovery.

# Part 11. From a forecast to an investment outcome

## S100 · Mean–variance exposure
### On the slide
Conditional utility: U(w)=wμ−(A/2)w²v.
First-order condition: μ−Awv=0.
Optimal unconstrained exposure: w★=μ/(Av).
Predicting μ is only one part of the investment decision.
### Teaching notes
Here μ=E[r∣information], v=Var(r∣information)>0 and A>0 measures risk aversion. The quadratic term penalizes variance of portfolio return wr. The second derivative is −Av<0, so the stationary point is the unique maximizer. This is a one-period conditional quadratic approximation, not a claim that every investor has exact quadratic utility. If leverage constraints apply, project the unconstrained solution onto the allowed interval for this scalar concave problem. If costs depend on changes in exposure, the decision also depends on the previous weight and cannot be obtained from this formula alone. Estimation errors in μ and v can therefore affect performance differently.

## S101 · The project's practical exposure rule
### On the slide
The target is y=r/σ̂ and the forecast is f̂ in those units.
Convert the conditional mean estimate to μ̂=σ̂f̂.
Using v̂=σ̂² and A=3 gives w=f̂/(3σ̂).
Clip weights to [−1,2] before evaluating raw excess returns.
### Teaching notes
Substitute the standardized forecast into the mean–variance formula: μ̂/(3v̂)=σ̂f̂/(3σ̂²). This explains why simply using f̂ as a raw capital weight defines a different strategy. Our practical rule uses only the prior volatility estimate and forecast available at the origin. Clipping limits short exposure to −1 and long exposure to 2. This introduces nonlinearity: doubling a forecast does not necessarily double the weight. A zero volatility estimate needs explicit numerical handling, though the historical data do not imply an economically riskless state. The practical rule is a transparent research convention, not a fully optimized execution model. Gross standardized paper payoffs f̂y remain a separate reported object.

## S102 · Turnover and transaction costs
### On the slide
Gross monthly excess payoff: qₜ=wₜrₜ.
Turnover: uₜ=|wₜ−wₜ₋₁|.
Net payoff: q_net,ₜ=qₜ−(c_bps/10,000)uₜ.
The first trade starts from cash and incurs its cost.
### Teaching notes
One basis point is 0.0001 in decimal return units. At 10 bps, moving from weight 0.5 to 1.2 costs 0.001×0.7=0.0007, or seven basis points of portfolio value under this simplified convention. Reversing from −1 to +1 incurs turnover two. Our calculation uses changes in target weights and omits weight drift, price impact, financing and stock-borrow costs. Those omissions can matter, especially with leverage. A cost sensitivity grid is more informative than a single favorable number. It also avoids equating a high gross signal payoff with deployable net returns. The source's multiplicative cost convention is documented separately from this additive convention.

## S103 · Sharpe ratio and annualization
### On the slide
Monthly Sharpe = mean(q)/sd(q).
Conventional annualized Sharpe = √12 × monthly Sharpe.
Var(Σₜ₌₁¹²qₜ)=12γ₀+2Σₖ₌₁¹¹(12−k)γₖ.
Serial covariance can invalidate square-root-of-time scaling.
### Teaching notes
Expand the variance of a sum into variances plus pairwise covariances. Under covariance stationarity, all variances equal γ₀ and lag-k covariance appears 12−k times, yielding the displayed expression. The usual annualization drops every γₖ for k>0. We report the standard convention for comparability, while acknowledging that managed returns and overlapping estimation windows can create dependence. A low-frequency uncertainty calculation should therefore account for serial covariance. Sharpe is undefined if return variance is exactly zero, and a positive Sharpe can come from ordinary persistent market exposure rather than unique timing information. Compare with the same-period benchmark and examine controlled alpha and costs.

## S104 · Lower MSE can coexist with lower Sharpe
### On the slide
Toy returns: (0.01,0.02,−0.01,−0.02).
Forecast A equals returns. Forecast B=(0.015,0.015,−0.015,−0.015).
A: MSE=0 and unannualized payoff Sharpe≈1.4434.
B: MSE=0.000025 and payoff Sharpe≈2.5981.
### Teaching notes
For this deterministic arithmetic example, let weight equal forecast and ignore costs. A's payoffs are (0.0001,0.0004,0.0001,0.0004), with mean 0.00025 and sample SD 0.000173205. B's are (0.00015,0.00030,0.00015,0.00030), with mean 0.000225 and sample SD 0.000086603. A earns a larger mean but a much larger variance. B therefore has worse forecast MSE yet higher Sharpe. The example demonstrates non-equivalent objectives, not a feasible perfect-foresight trading rule or evidence from historical markets. A common positive rescaling leaves Sharpe unchanged without costs or clipping, while squared error changes. This is another reason forecast calibration and investment evaluation require distinct analysis.

## S105 · Alpha and benchmark spanning
### On the slide
q_model,ₜ = α + b q_benchmark,ₜ + eₜ.
α asks about an average component beyond this linear exposure.
Market-controlled and historical-average-controlled alpha differ.
Correlation near one does not prove exact spanning.
### Teaching notes
The regression projects model strategy returns onto the chosen benchmark return and a constant. A high model Sharpe can disappear into b times a strong benchmark. Conversely, a positive estimated alpha is uncertain and sensitive to which benchmark enters. HAC standard errors acknowledge dependent residuals but do not correct for searching many configurations. If strategy returns equal the benchmark exactly, the true residual variance is zero, so a conventional t-statistic is undefined rather than meaningful evidence. The project handles such numerical degeneracy explicitly. Alpha also depends on the return definition: a standardized mathematical strategy and a constrained raw-return strategy can have different exposures and different interpretation.

# Part 12. Uncertainty and research inference

## S106 · Paired forecast comparisons
### On the slide
Define dₜ=(yₜ−hₜ)²−(yₜ−f̂ₜ)².
Positive mean d favors the model.
Pairing uses identical realized targets for both methods.
Dependence determines the uncertainty of the sample average.
### Teaching notes
Unpaired comparisons ignore that a volatile month makes both models' squared errors large. The paired difference removes some shared variation and directly targets expected loss improvement. Its units are squared target units, not percent return. If the target is volatility standardized, label those units accordingly. The sample mean estimates an average over the evaluation path, but economic regimes may make that path nonstationary. R² rescales this improvement by benchmark SSE and is nonlinear, so its interval need not be the same as a rescaled fixed-denominator mean-loss interval. We compute comparison statistics from the stored monthly rows and preserve the exact same dates.

## S107 · Moving-block bootstrap
### On the slide
Resample contiguous month blocks of length 12.
Use the same sampled months for model and benchmark.
Recompute the full statistic in each of 499 resamples.
The project also checks block lengths 6 and 24.
### Teaching notes
IID resampling breaks short-range temporal dependence. Moving blocks retain dependence within each selected segment, while concatenating them introduces artificial boundaries. The block length trades dependence preservation against the number of effectively distinct blocks. Under appropriate stationarity and weak-dependence conditions, block bootstrap can approximate sampling uncertainty. It cannot automatically repair structural breaks, tiny samples or an adaptive researcher choosing the best result after inspection. Our intervals generally condition on the already fitted forecast paths rather than rerunning all training and tuning in every bootstrap replicate. That distinction omits some procedure-selection uncertainty. With 499 resamples, tail quantiles also carry Monte Carlo approximation error.

## S108 · HAC standard errors
### On the slide
For a mean difference: Var(d̄)≈Ω/T.
Ω̂=γ̂₀+2Σₖ₌₁ᴸ(1−k/(L+1))γ̂ₖ.
Newey–West uses tapered lag covariances.
The project's main HAC lag choice is L=4.
### Teaching notes
Under a stationary weakly dependent process, the long-run variance Ω sums covariance over all positive and negative lags. A finite-sample estimator truncates that sum and applies Bartlett weights that decline to zero. For regression alpha, the same principle applies to score vectors xₜeₜ within a sandwich covariance matrix: inverse design moments surround the estimated long-run score covariance. The familiar OLS variance formula assumes away those serial correlations and conditional variance changes. HAC is asymptotic, so a t-statistic in a short or highly unstable sample can still be unreliable. A different lag choice can change the estimate, which is why sensitivity matters. HAC also does not remove omitted-benchmark bias.

## S109 · Forecast tests and nested-model caveats
### On the slide
Diebold–Mariano-style tests study mean loss differences.
Estimated nested models can distort naive comparisons.
Clark–West-type adjustments address particular nested settings.
No generic test certifies all adaptive nonlinear searches.
### Teaching notes
A larger model can lose in finite sample under a true smaller model because its additional estimated coefficients add noise, even when population forecast ability is equal. Some nested-model tests adjust for that expected estimation cost under specific assumptions. Those adjustments are not automatically valid for every RFF ensemble, heavily regularized procedure, rolling validation rule or nonstationary return series. The project primarily reports paired loss differences with dependence-aware uncertainty and controlled strategy comparisons. If introducing a formal named test in the final assessed talk, state its loss, null, sample scheme and reference assumptions. Do not attach a familiar test name to a statistic merely because both compare average squared errors.

## S110 · Statistical significance and search
### On the slide
A confidence interval containing zero leaves the direction uncertain.
It does not prove the models are equivalent.
Searching many windows, P values and penalties increases false discoveries.
A final chosen protocol needs independent evaluation.
### Teaching notes
A 95% interval describes a method's repeated-sampling coverage under its assumptions. It is not a 95% posterior probability that the parameter lies in the realized interval. Formal equivalence requires a prespecified economically meaningful tolerance and a suitable test or interval entirely inside it. We did not perform a familywise correction for all exploratory searches, nor a full researcher-selection bootstrap. Therefore a favorable isolated alpha t-statistic is exploratory. The 2001 holdout label in the original configuration was retrospective and cannot restore pristine historical preregistration. The later 2021–2025 check was run separately but still uses a revised dataset and only 60 months. Transparent qualification is part of the result.

# Part 13. Controlled synthetic experiments

## S111 · Why synthetic data comes first
### On the slide
Known f★ and σ² separate estimation error from noise.
Independent training draws reveal Monte Carlo variability.
One factor changes at a time where feasible.
A fixed test bank makes uncertainty conditional on that bank.
### Teaching notes
Historical markets offer no direct observation of true conditional means. Synthetic designs let us verify the implementation and test mechanisms before interpreting finance. The medium suite stores 16,912 seed-result rows plus 65,536 temporal forecast rows. Static A1–A6 settings generally use 20 training seeds and a fixed 2,048-point test bank. A7 uses eight generated time paths. Some DGPs are nested fixed truths, while others compare matched families at each dimension; that distinction is recorded. These runs demonstrate mechanisms at the selected finite sizes. They do not estimate the unknown financial DGP or validate every asymptotic theorem. Source: configs/synthetic_medium.json, docs/synthetic_results.md and artifacts/synthetic_medium/.

## S112 · A1: a fixed nested linear truth
### On the slide
Ambient dimension 256 with signal in the first 16 coordinates.
Signal variance 1 and training sizes 32 or 64.
Noise variances 0.04, 0.25 and 1.
Fitted prefixes vary P across the interpolation threshold.
### Teaching notes
The signal coefficients in the first 16 coordinates decrease like j⁻¹ᐟ² and are normalized to signal variance one. This keeps the truth fixed while small fitted models omit some signal. Dense resolution near P=N exposes the instability predicted by inverse moments. We record training and test loss, coefficient norms, condition diagnostics and realized ranks. The experiment does not simply plug the exact correctly specified formula into all P values, because P<16 is misspecified and the ambient construction matters. Comparing noise levels tests whether the interpolation spike is driven by fitting noise. The synthetic sequence is deliberately more controlled and often higher-SNR than monthly equity prediction.

## S113 · A1: the observed interpolation spike
### On the slide
N=64 and noise variance 0.25.
Mean test MSE: P=4: 0.6621, P=16: 0.3302.
P=64: mean 3,035.06 but median 15.03.
P=128: 1.0382 and P=256: 1.1004.
### Teaching notes
The first decline reflects recovery of omitted signal. The enormous mean at P=64 reflects rare near-singular draws and the heavy-tail issue explained earlier. A median of 15.03 is already poor but vastly smaller than the mean, so a single summary would mislead. At P=63 the mean is about 9.542 and at P=65 about 22.232. Beyond interpolation the risk falls sharply, then increases slightly between 128 and 256 as signal loss competes with variance reduction. These 20-draw means are finite Monte Carlo outputs even where the ideal Gaussian expected risk is infinite. We do not describe them as stable estimates of a finite population moment. Source: A1 stored results.

## S114 · A1: the role of noise
### On the slide
At N=64 and P=128, mean ridgeless test MSE is
0.5950 with noise variance 0.04,
1.0382 with noise variance 0.25,
2.5933 with noise variance 1.
### Teaching notes
Higher noise both raises the irreducible outcome-error floor and gives the interpolator more label noise to fit. To isolate model error, subtract the known noise variance from expected outcome error, while recognizing finite test-bank fluctuations. The noise term in the conditional risk formula contains σ², so it grows directly with noise scale. In a zero-noise correctly specified full-rank underparameterized case, OLS can recover the true coefficient exactly. In a wide no-noise case, null-space signal loss can still remain. The mechanism therefore has two distinct ingredients: fitted-noise amplification and unidentified signal. Their relative sizes determine whether the second descent is useful.

## S115 · A2: ridge removes much of the spike
### On the slide
N=P=64, noise variance 0.25.
Mean MSE: λ=0 gives 3,035.06.
λ=0.001 gives 3.7492, λ=0.01 gives 1.4880.
λ=0.1 gives 0.7358 with EDF≈46.69.
### Teaching notes
The test MSE at λ=1 is about 0.7578 with EDF≈24.54, slightly worse than λ=0.1 in this slice. This is the finite bias–variance tradeoff: moderate shrinkage suppresses tiny singular directions while excessive shrinkage eventually discards useful signal. At λ=0.001 the EDF is still about 61.90, yet clipping the most unstable directions dramatically reduces the mean. Hence a small EDF change near interpolation can have a large risk effect. We report a prespecified grid rather than claim λ=0.1 is universally optimal. The result demonstrates that observing a ridgeless double-descent curve does not establish ridgeless superiority over tuned ridge.

## S116 · A3: covariance spectrum
### On the slide
N=64, P=128, head-aligned signal and noise variance 0.25.
Flat spectrum: ridgeless MSE 1.0175, ridge λ=0.1 gives 0.9578.
Slow decay: 0.5569 versus 0.4165.
Rapid decay: 2.8837 versus 0.3169.
### Teaching notes
Flat eigenvalues equal one, slow decay follows approximately j⁻⁰·⁶, and rapid decay follows an exponential form with the experiment's recorded scale. The signal is normalized to variance one and aligned with the first four principal directions. Slow decay provides a favorable balance in this finite setup. Rapid decay is excellent for ridge here but poor for ridgeless because small singular directions can become costly when the effective tail is inadequate. These comparisons directly refute the simplistic claim that faster eigenvalue decay always improves interpolation. The experiment uses controlled matched DGPs, not one universal infinite-dimensional covariance sequence. An orthogonal rotation preserves predictions when all corresponding quantities rotate consistently, which we verify as a numerical invariance.

## S117 · A4: signal alignment
### On the slide
At N=64, P=128, move equal-variance signal from head to tail.
Slow spectrum: ridgeless MSE rises from 0.5569 to 1.3851.
Rapid spectrum: ridgeless MSE rises from 2.8837 to 13.8588.
Ridge helps, but cannot guarantee recovery of weak directions.
### Teaching notes
Equal signal variance does not mean equal coefficient norm when eigenvalues differ. To place the same predictive variation in a weak direction, coefficients must be larger. Such signal is difficult to distinguish from noise using a short training sample. For rapid decay, λ=0.1 reduces MSE to about 0.3169 for head alignment but only 1.4631 for tail alignment. Shrinkage protects variance while also suppressing weak-direction signal. This is why an isotropic random-coefficient theorem and a head-aligned benign-overfitting theorem can yield different optimal regularization behavior. Geometry includes both the spectrum and where the signal sits within it. Source: A4 seed tables.

## S118 · A5: the zero-signal control
### On the slide
Independent unit-variance outcomes, N=64 and P=256.
Ridgeless MSE without an intercept: 1.3098.
At λ=1,000: MSE≈0.9888 and slope EDF≈0.254.
With an intercept, strong ridge approaches the training mean.
### Teaching notes
The fixed test bank's oracle zero-forecast MSE is about 0.988856 rather than exactly one because a finite sample mean of squared noise fluctuates. Strong-ridge no-intercept clean prediction error is only about 0.000004. With an intercept, strong-ridge MSE is about 1.002237 and total EDF about 1.250032, close to the sample-mean forecast's 1.002258. The mean-estimation noise explains why adding an intercept can slightly worsen risk when the true mean is known to be zero. In finance we do not know that mean, so omitting it requires justification. A zero-signal simulation is a diagnostic control, not evidence that historical predictors have zero signal.

## S119 · A6: a nonlinear truth that features can learn
### On the slide
G ∼ N(0,I₅), with noise variance 0.25.
f★(G)=√2 sin(1.5G₁)+(0.75/√2)(G₂²−1)+0.5G₁G₃.
At λ=0.01: linear MSE 1.7431.
RFF MSE falls from 1.7433 at P=32 to 1.2922 at P=256.
### Teaching notes
The function combines a periodic term, a centered quadratic term and an interaction. A linear regression in original G cannot represent these components exactly. RFF with enough nonlinear directions can approximate more of the conditional mean. The coefficients here should not be read as separate unit-variance contributions without checking dependence between terms. The experiment uses N=64, an intercept, bandwidth one and normalized features. At λ=0.1 the P=256 gain is much smaller, showing that approximation capacity and shrinkage interact. Ridgeless P=64 has MSE about 107.416, while P=256 gives about 1.519. Genuine nonlinear information can help without making interpolation the best estimator.

## S120 · A6: uncertainty of the nonlinear gain
### On the slide
Paired RFF-minus-linear MSE at P=256, λ=0.01:
mean difference −0.4510.
95% training-seed t interval [−0.5051,−0.3968].
Monte Carlo standard error 0.02587, conditional on the test bank.
### Teaching notes
A negative difference favors the RFF model. Each training seed supplies a pair of losses on the same fixed test bank, so the standard error uses the sample SD of paired differences divided by √20. A t interval with 19 degrees of freedom reflects finite Monte Carlo variation across training draws under this setup. It does not integrate over every possible test bank, DGP or hyperparameter choice. This is the strongest controlled evidence here for H1: extra nonlinear features recover signal intentionally present in the DGP. It does not transfer the numerical gain to financial returns. The point is to show that the implementation can recover a real mechanism before questioning whether that mechanism is strong in history.

## S121 · A7: nonstationarity
### On the slide
N=64 rolling fits on 192-observation generated paths.
At P=16, λ=0.1, mean MSE is
0.3359 stationary, 1.1336 after a sign break,
0.6023 with coefficient drift, 2.1315 after a volatility shift.
### Teaching notes
Eight paths provide 128 evaluations each. The stationary signal loads on four leading coordinates. The break reverses signs halfway through. Drift rotates signal toward a different set of coordinates. The volatility shift triples noise SD from 0.5, which multiplies its variance by nine in the shifted regime. A rolling estimator learns from data generated under old relationships, so its training objective can be well solved while its next-period target changes. Monte Carlo SEs in this slice are approximately 0.0124, 0.0391, 0.0199 and 0.1203. These are controlled stress tests, not estimates of how often actual financial regimes change. Source: A7 path-level output.

## S122 · Numerical validation of the implementation
### On the slide
31 meaningful tests passed in the completed research run.
16 saved historical forecasts refit within a 10⁻¹⁰ tolerance.
Maximum observed refit difference: 6.03×10⁻¹³.
Finite-bank bias–variance identity residual: 2.28×10⁻¹³ or smaller.
### Teaching notes
The tests cover pseudoinverse behavior, minimum norm, primal–dual ridge agreement, centered intercept handling, EDF, chronological data boundaries and trading calculations. They establish internal numerical consistency for exercised cases, not validity of every economic assumption. The historical refit check reconstructs selected stored forecasts from source data and configurations. The bias–variance identity uses the finite seed population variance with divisor S so that its algebra is exact on the test bank. Using the usual unbiased S−1 divisor would change that identity by a known factor. These checks reduce implementation risk. They do not compensate for missing point-in-time data or inaccessible paper versions.

# Part 14. Historical findings and mechanism checks

## S123 · Scope of the completed historical runs
### On the slide
Main grid: N=12,60,120 and P=2 through 600.
Three random-feature seeds, fixed penalties and chronological CV.
A separate N=12 slice reaches P=12,000.
More than 1.1 million main forecast rows share one historical path.
### Teaching notes
The main grid uses P=2,12,24,60,120,240,600 and penalties 0,0.001,0.1,1,10,1,000,10⁹, with and without an intercept and seeds 11,29,47. Its 1,100,988 forecast rows count configurations, seeds and dates, not independent observations. Additional studies include centering, matched EDF, costs, bandwidths, publication lag, alternative preprocessing, expanding training, a later sample check and historical donor-block placebos. The large-P slice uses three fixed penalties rather than the full CV grid. The project therefore completes a meaningful reduced-scope investigation while leaving the paper's full 1,000-draw scale unexecuted. Source: configs/ and docs/computational_profile.md.

## S124 · The favorable anchor beyond its headline
### On the slide
N=12, P=12,000, no intercept, λ=1,000.
Historical-average-relative R²: 5.2613%.
Paired loss improvement CI: [0.0350,0.1051] standardized squared units.
Practical net Sharpe gain: 0.0341, CI [−0.1629,0.2303].
### Teaching notes
This is deliberately favorable evidence that must remain in the account. Forecast loss improves over the matched rolling historical average in this original-style slice, with the project's paired block interval above zero. Yet translating those forecasts to the constrained raw-return rule and charging costs gives a much less decisive economic comparison. The Sharpe interval includes substantial losses and gains. Both findings can hold because squared error and Sharpe are different, and strategy costs and scaling intervene. Adding an unpenalized intercept to this same large-P penalty setting weakens the forecast improvement: historical-average-relative R² is about 0.1346% and its loss interval [−0.00984,0.01353] spans zero. These comparisons diagnose specification sensitivity.

## S125 · Twelve thousand columns behaving like a mean
### On the slide
N=12, P=12,000, intercept and λ=10⁹.
Total EDF≈1.000011.
Forecasts are numerically almost identical to the rolling mean.
Observed net Sharpe difference is about −2.54×10⁻⁸.
### Teaching notes
The historical-average-relative R² is about 1.60×10⁻⁸ as a raw decimal and the forecast correlation is approximately one. Its net Sharpe-difference interval is roughly [−1.23×10⁻⁷,7.68×10⁻⁸]. This behavior matches the exact strong-shrinkage limit derived earlier. We do not call the comparison a formal equivalence test because no equivalence margin was prespecified. The important mechanistic claim is concrete: nominal P can be enormous while the fitted function's label sensitivity is almost entirely the intercept. Such performance is not evidence that 12,000 active predictor directions generated the return. Source: large-P EDF and benchmark outputs.

## S126 · The centering experiment
### On the slide
N=12, P=240, λ=1,000, historical-average R².
No centering: 3.8494% with EDF 0.2686.
Restored unpenalized intercept: 0.0501% with EDF 1.2152.
Equivalent restored-centering implementations agree to 8.33×10⁻¹⁶.
### Teaching notes
The six variants intentionally distinguish operations often described loosely as demeaning. Feature-only centering gives R² about 3.5389%, a penalized constant about 3.8566%, and response-only centering without restoration about 3.5196%. Their paper-strategy Sharpes also differ substantially, showing that a favorable R² can coexist with an unfavorable exposure pattern. Two correct implementations of the same restored intercept agree to numerical precision, validating the algebra rather than claiming a new economic result. A penalized constant resembles the no-intercept fit here because it shrinks, while an unpenalized mean remains. This experiment supports a material mean/specification mechanism without proving that every original gain comes from it.

## S127 · Matched total EDF across dimensions
### On the slide
At target EDF=3, intercept-model R² is
−0.4714% at P=12, −0.0070% at P=60,
0.3229% at P=240 and 0.2695% at P=600.
The pattern is modest and nonmonotone after sensitivity is matched.
### Teaching notes
The corresponding no-intercept R² values are about 3.8075%, 4.6981%, 5.1240% and 4.9115%. This contrast reinforces the intercept mechanism, while within-specification changes show that geometry still matters after equalizing trace sensitivity. The experiment targets total EDF 1.5,3,6,9 across selected dimensions and both intercept treatments. A scalar root-finding procedure chooses a penalty based only on the training design to reach the target. Maximum achieved EDF error is about 7.28×10⁻¹³. Equal EDF does not force equal kernels, eigenvectors or individual shrinkage values, so the remaining differences are not paradoxical. Source: EDF-match output and docs/results.md.

## S128 · Main CV results at P=600
### On the slide
Intercept model, practical net Sharpe after 10 bps costs.
N=12: R² −0.4245%, Sharpe 0.4495 versus HA 0.4070.
N=60: R² 0.2744%, Sharpe 0.4086 versus HA 0.4261.
N=120: R² 0.1039%, Sharpe 0.5477 versus HA 0.5796.
### Teaching notes
The Sharpe-gain 95% paired block intervals are approximately [−0.0033,0.1087], [−0.1174,0.0704] and [−0.1331,0.0559] respectively. They all include zero under this exploratory inference setup. Total EDF averages about 6.14,18.64 and 21.67 across the windows, so the main CV fits are not all equivalent to a constant. R² is relative to the same-window historical average on each window's own eligible dates. That date difference motivates the common-period comparisons later. The mixed signs across prediction and strategy metrics are expected because they target different functionals. Source: main historical ensemble and paired-inference tables.

## S129 · Favorable smaller models remain competitive
### On the slide
N=120, P=24, CV with intercept:
R² 0.5060%, net Sharpe 0.6365 versus HA 0.5796.
Linear ridge net Sharpe: 0.6671.
Both Sharpe-gain intervals include zero in this exploration.
### Teaching notes
The nonlinear P=24 Sharpe gain is about 0.0569 with interval [−0.0197,0.1394], while linear ridge's gain is about 0.0875 with interval [−0.0323,0.2117]. The linear model's historical-average R² is negative, about −0.4367%, despite its favorable Sharpe. Reported HAC alpha t-statistics around 2.16 for P=24 and 2.46 for linear ridge concern a different estimand and do not override the Sharpe intervals or multiplicity concerns. These findings prevent a selective negative story as well as a selective positive one. Small models can look attractive, but the completed evidence does not establish a stable optimal model chosen independently of the results.

## S130 · The historical-average denominator matters
### On the slide
Common evaluation period: January 1940–December 2020.
N=12, P=600 CV R² versus rolling HA: −0.5610%.
The same forecasts versus expanding HA: −6.1527%.
A noisier benchmark can make an identical model look better.
### Teaching notes
On the common period, expanding-mean MSE is about 1.18819 while the rolling-12 mean MSE is about 1.25426 in standardized target units. The larger denominator for the noisier benchmark produces a more favorable R². The model forecast path is unchanged. For N=60,P=600, R² is about 0.3447% versus rolling HA but −0.3151% versus expanding HA. For N=120,P=600, the corresponding values are about 0.1039% and 0.3420%. This illustrates why a benchmark is a substantive choice rather than a reporting detail. Longer averaging can help if mean stability outweighs the benefit of adaptation.

## S131 · Costs change the economic comparison
### On the slide
N=120, P=600 CV with intercept.
Model Sharpe at 0,10,25 bps: 0.5724,0.5477,0.5105.
HA Sharpe: 0.5836,0.5796,0.5737.
Mean monthly turnover: model 0.4143, HA 0.0646.
### Teaching notes
At 10 bps, the model's approximate annual arithmetic cost drag is 12×0.001×0.414337≈0.004972, or 0.4972 percentage points of raw return. For HA it is about 0.0775 percentage points. These calculations are differences in annualized mean payoff under the project's simplified cost convention, not a fully funded annual wealth accounting. Higher turnover explains why modest gross timing differences may not survive costs. A cost level should reflect market, instruments and execution assumptions, which are not fully modeled here. The sensitivity grid therefore supports a conditional comparison. It does not certify deployable capacity or include impact and financing.

## S132 · Ensembling with clipping and transaction costs
### On the slide
Average forecasts then trade and average separately traded strategies can differ.
clip(mean forecast) need not equal mean clip(forecast).
|mean change in weight| ≤ mean |change in weight|.
The chosen ensemble rule is part of the economic experiment.
### Teaching notes
For two unconstrained proposed weights 3 and−1, averaging then clipping to[−1,2] gives 1, while clipping first and averaging gives 0.5. Transaction costs introduce another nonlinearity: offsetting changes across component strategies can reduce turnover when the net position trades as one portfolio. The absolute-value inequality follows from the triangle inequality. In our main analysis we average forecasts first and apply the shared practical exposure rule to that ensemble. The per-seed gross paper-strategy summary answers a different question. These distinctions explain why comparing aggregation choices must hold the trading implementation fixed or clearly label the changed estimand. More seed averaging is not free independent evidence about market returns.

## S133 · Bandwidth and information-set sensitivity
### On the slide
N=12, P=600 CV, intercept, net Sharpe gain versus HA.
Bandwidth 2: +0.0424, bandwidth 1: −0.0829.
Bandwidth 4: −0.0038.
Extra inflation lag: +0.0038, removing lagged return: −0.0150.
### Teaching notes
The R² values are respectively about −0.4245%, −7.1725%, −0.2892%, −1.0332% and −2.1078%. These changes show that the selected nonlinear representation and information timing affect conclusions. Bandwidth one here means a smoother raw Gaussian-kernel scale than bandwidth two under the projection convention, though subsequent standardization complicates the exact kernel interpretation. Removing lagged return changes the information set, so it is not merely a robustness check of the same model. The extra inflation lag trades possible information loss against stricter availability. Sensitivity does not prove a model is useless, but it limits claims that one favorable setting reveals a stable economic law.

## S134 · Preprocessing and window adaptation
### On the slide
1980–2020, P=24 with intercept and CV.
Expanding preprocessing gives R² −0.0282%, gross Sharpe 0.5321.
A fixed initial 1930–1939 transform gives R² −2.5532%, Sharpe −0.2023.
Historical scaling is part of the estimator.
### Teaching notes
The comparison holds the broad model family fixed while changing how predictor scales adapt. A fixed early transform can become inappropriate decades later as predictor distributions change. An expanding transform uses only historical observations but continually updates its scale. This is not equivalent to full-sample normalization, which would leak future data. Rolling estimation windows and expanding estimation windows face a related bias–variance and adaptation tradeoff. The result is one retrospective sensitivity analysis, not proof that expanding scaling always dominates. It warns that a model described only by feature count and penalty is underspecified without its preprocessing history. Source: preprocessing robustness outputs.

## S135 · A later historical check
### On the slide
2021–2025 provides 60 additional monthly targets.
At P=600 with intercept, R² is
−0.8946% for N=12, −2.6719% for N=60,
−3.6394% for N=120.
### Teaching notes
Net model versus HA Sharpes are approximately 0.5466 versus 0.6079,0.3772 versus 0.6418, and 0.5786 versus 0.7143. This later check does not strengthen a claim of stable incremental nonlinear performance. Its limits are substantial: 60 months is short, adjacent forecasts depend on overlapping training windows, current data are revised, and provider changes affect some series beginning in 2022. The historical research had already informed methodological choices, so this is not a fully preregistered independent trial. Nonetheless it is useful evidence because the favorable early-sample story does not automatically continue. We preserve the result and its caveats rather than retroactively retuning the model to make it positive.

## S136 · Historical donor-block placebos
### On the slide
Use N=12, P=240 over 1980–2020.
Predictor donor blocks end before the current training period.
Preserve local block structure while breaking contemporaneous alignment.
Twenty randomization seeds give a descriptive reference distribution.
### Teaching notes
Each placebo chooses a historical predictor block and its following feature observation, while the evaluation target path remains fixed. The donor's next observation precedes the current training start, preventing future donor information. This preserves some local predictor dependence but does not preserve all cross-block temporal relationships or guarantee exchangeability. There are 9,840 donor selections and 123,984 stored forecast rows across the experiment, not that many independent null outcomes. The null is a deliberately constructed no-current-alignment diagnostic. It differs from permuting IID rows and from the exact public B bootstrap, whose driver has a missing function. We report descriptive null ranges rather than claiming an exact randomization p-value.

## S137 · What the placebo comparison shows
### On the slide
All four actual R² values fall inside their descriptive placebo ranges.
No-intercept fixed model: actual R² 3.6603%, null range 3.3658–3.6765%.
Intercept fixed model: actual 0.0356%, null −0.0881–0.0595%.
Some economic alignment evidence remains configuration-dependent.
### Teaching notes
For no-intercept fixed shrinkage, actual gross paper-strategy Sharpe 0.4098 exceeds the descriptive placebo 95% range approximately−0.0049 to 0.3169, which must remain visible. With intercept and fixed strong ridge, actual Sharpe 0.3985 is close to HA0.3967 and lies within the placebo range 0.3925–0.4010. The CV no-intercept actual R²2.8012% and intercept actual−0.7391% also lie within their reference ranges. Twenty seeds and the donor construction do not justify an exact p-value or a universal no-signal conclusion. The results suggest that mean/shrinkage structure explains much of forecast-level performance while leaving some alignment-sensitive payoff behavior to investigate.

## S138 · What the historical evidence supports
### On the slide
The original-style favorable anchor is real in our executed slice.
Intercept and benchmark controls materially change its interpretation.
Large nonlinear models show no stable net advantage across our checks.
The results remain conditional on this data and estimator family.
### Teaching notes
This conclusion combines rather than suppresses mixed evidence. We observe synthetic double descent, a controlled nonlinear gain, a close positive historical anchor, and selected favorable smaller models. We also observe shrinkage toward the mean, weaker intercept-aware gains, broad economic intervals, benchmark sensitivity, costs and later-sample deterioration. That pattern supports a cautious mechanism-based interpretation: nominal complexity can recover approximation structure, but nominal dimension is not itself evidence of new economic information. The completed work does not prove that every nonlinear model fails, nor that the conditional equity premium is constant. A stronger conclusion requires independent data, better real-time vintages and a locked evaluation protocol.

# Part 15. Computation, reproducibility and research limits

## S139 · Efficient computation
### On the slide
Reuse one decomposition across a fixed penalty path.
Use the dual when P is much larger than N.
Main fit loop took about 206 seconds in the recorded run.
A full 1,000-seed historical sweep remains unvalidated.
### Teaching notes
The complete main run took about 231 seconds including output writing, and the separate large-P slice about 37 seconds. These are measurements on the recorded local environment, not portable performance guarantees. In a five-repeat microbenchmark, the SVD path took about 0.108–6.951 milliseconds versus 0.447–31.571 milliseconds for four separate explicit fits, with decomposition diagnostics included. That comparison should not be advertised as a universal algorithm speed ratio. Prediction agreement was within 2.61×10⁻¹⁵. The full runner and some analysis stages retain many forecast rows in memory, so extrapolating linearly to 1,000 seeds risks a substantial memory increase. Streaming aggregation would be needed before claiming that scale is production-ready.

## S140 · Evidence and reproducibility
### On the slide
Every result links to data, configuration, seed and output rows.
Raw data hashes identify the inspected snapshot.
Independent implementation avoids copying unlicensed source code.
Source inspection and executed reproduction are labeled separately.
### Teaching notes
The project records original papers, inspected repositories, source hashes, experiment manifests, aggregate tables and saved row-level forecasts. A clean code repository alone does not guarantee reproducibility if raw data cannot be redistributed, so the downloader and manifest document acquisition. B's public code has no permissive license, while a requested third-party repository is MIT but contains material of distinct upstream provenance. We inspected those implementations without importing them into our package. Four earlier milestone commits record the research development. Some outputs are intentionally ignored because they contain raw data, local source papers or large forecast tables. Reproducibility is strongest when another researcher can rebuild a specific number and see exactly which assumptions differ from a source.

## S141 · What remains incomplete
### On the slide
Latest Paper C full-text and final-supplement access remain incomplete.
Exact source-vintage and real-time data reconstruction remain incomplete.
The original 1,000-draw full grid has not been reproduced.
Selection-adjusted inference and realistic execution remain future work.
### Teaching notes
Other limits include only three historical feature seeds,20 static synthetic seeds,eight nonstationary paths and 20 placebo seeds. These are enough for informative mechanisms but modest for tail estimation or robust empirical ranking. The block bootstrap generally conditions on fitted forecast paths rather than refitting the entire selected procedure. No broad multiple-testing correction, formal equivalence margin, cross-sectional stock study or trained-network extension was completed. We also do not include borrowing, financing, market impact or revised-to-real-time data conversion. These are not reasons to discard the work. They identify precisely which stronger claims the present evidence cannot support and where additional effort would be most valuable.

## S142 · Economic interpretation limits
### On the slide
The study evaluates excess-payoff streams under explicit weight rules.
It omits financing, borrowing, price impact and detailed weight drift.
Compounded excess payoffs are not automatically funded total wealth.
A backtest is evidence about a convention, not a deployment guarantee.
### Teaching notes
A leveraged portfolio requires a financing model, and a short position can require borrowing fees and collateral. If a reported return subtracts a risk-free asset first, compounding one plus that excess payoff does not reconstruct the investor's full wealth without adding the funding leg consistently. The paper strategy using standardized returns has a further volatility-managed interpretation. These distinctions matter when converting statistical forecasts into economically meaningful claims. The project keeps the standardized paper payoff and the constrained raw-return rule separate, and labels the simplified cost convention. A deployable strategy would require additional execution, funding and operational assumptions beyond what the current research establishes.

## S143 · A defensible research conclusion
### On the slide
Overparameterization can improve approximation and reduce fitted-noise risk.
Ridge and data geometry determine how much nominal complexity is active.
Historical predictive gains do not automatically imply incremental trading value.
The strongest conclusion is conditional rather than universal.
### Teaching notes
A classroom answer should connect the mathematics to the evidence: the pseudoinverse can generalize when covariance geometry makes noise fitting cheap and important signal remains learnable. The Gaussian exact formula exhibits the variance decline and competing null-space bias. Ridge explicitly controls unstable directions, and a restored intercept exposes the historical-average limit. Our nonlinear synthetic DGP demonstrates a true approximation benefit, while historical controls show why a positive gross anchor alone cannot establish robust economic alpha. This is a substantive conclusion because it identifies mechanisms and limits rather than simply reporting whether a chart looks favorable. It also explains why the papers can emphasize different findings without a single logical contradiction.

## S144 · The next experiments with the highest value
### On the slide
Obtain and audit the latest lawful Paper C full text.
Lock a protocol before evaluating additional independent data.
Increase feature-seed coverage and stream large-scale outputs.
Use real-time vintages and more complete economic frictions.
### Teaching notes
A larger grid alone is not the most valuable next step because it can increase search flexibility. First resolve source-version ambiguity and specify the model, baseline, metric, tuning rule and economic tolerance in advance. Then increase seed coverage to measure random-feature uncertainty without changing the selected method. Add independent historical markets or genuinely future outcomes with careful availability checks. If deployment is the objective, incorporate financing, trade sizing, realistic turnover and price impact before optimizing a strategy. A cross-sectional extension would answer a different question and should retain its own data universe, delisting treatment and portfolio controls rather than borrowing aggregate-market conclusions.

# Part 16. Worked exercises and oral-defense answers

## S145 · Worked exercise: a minimum-norm fit
### On the slide
X=[1 2] and y=3.
XXᵀ=5, so β̂=Xᵀ(3/5)=(0.6,1.2).
Every interpolator is β̂+t(−2,1).
Its squared norm is 1.8+5t².
### Teaching notes
Check the fit:1×0.6+2×1.2=3. Check orthogonality: (0.6,1.2)ᵀ(−2,1)=0. Expanding the norm of β̂+tv therefore has no cross term and adds t²‖v‖²=5t². This proves minimality for this example. If the future feature vector is (2,−1), its prediction is zero under β̂ but−5t for the alternative fit. Thus the unobserved null direction can matter later. Ask yourself whether changing the second feature's units changes the chosen minimum-norm function. It generally does because Euclidean norm is coordinate-dependent. A prior or explicit standardization defines which coefficient sizes are considered comparable.

## S146 · Worked exercise: ridge in one direction
### On the slide
Take N=10, s²=20 and λ=0.5.
Then a=Nλ=5 and h=20/(20+5)=0.8.
Ridge retains 80% of that fitted label component.
The contribution to slope EDF is 0.8.
### Teaching notes
If the projected label uᵀy equals 3, the fitted projection is h×3=2.4. The coefficient along v is s/(s²+a)×3=√20/25×3≈0.5367. Compare the ridgeless coefficient 3/√20≈0.6708. Notice the shrinkage factor concerns the fitted signal component, not simply subtracting 0.5 from the coefficient. If a second direction has s²=0.2, the same penalty gives h≈0.03846, so it contributes much less EDF. This is a quick numerical test of whether you understand the SVD filter. If a software package uses sum-SSE penalty λ_sum, use 5 rather than 0.5 to reproduce this calculation.

## S147 · Worked exercise: intercept and EDF
### On the slide
N=4 and centered singular-value squares are 9,1 and 0.
Let Nλ=1.
Slope EDF=9/10+1/2=1.4.
Total EDF=2.4 after adding the unpenalized intercept.
### Teaching notes
The zero singular direction contributes zero even at positive penalty. As λ tends to zero, total EDF tends to 3, because the centered slope rank is 2 and the intercept adds 1. It does not tend to P+1 unless the relevant rank conditions hold. As λ grows, slope EDF tends to zero and total EDF tends to 1. If N=4 and the centered slope rank were 3, the ridgeless total would be 4. Try to construct two different sets of shrinkage values whose sum equals 1.4. They have equal EDF but can fit different label patterns. This reinforces why matched EDF is a diagnostic summary rather than a complete specification of model complexity.

## S148 · Worked exercise: exact risk and noise floor
### On the slide
N=20, P=40, τ²=1 and σ²=0.25.
Overparameterized bias=1−20/40=0.5.
Noise amplification=0.25×20/(40−20−1)=5/19.
Total outcome risk=0.5+5/19+0.25≈1.0132.
### Teaching notes
The excess risk is 0.7632 and the future-noise floor adds 0.25. If someone reports only 0.7632 as prediction MSE, ask whether they mean conditional-mean error or noisy-outcome error. If P changes to 21, the inverse moment no longer exists under the ideal Gaussian assumptions, because P=N+1. One individual fit can still give a finite numerical loss. If σ²=0, the noise divergence disappears, but the lost-signal bias 0.5 at P=40 remains. If β★ lies in a known small subspace that we exploit, a different estimator can have much smaller risk than the isotropic minimum-norm rule. The formula describes a particular information and estimator setup.

## S149 · Worked exercise: one random-feature pair
### On the slide
One frequency ω=1, inputs g=0 and g′=π/2.
Feature vectors are(1,0) and(0,1).
Their inner product is 0=cos(−π/2).
Averaging many sampled pairs approximates a chosen kernel.
### Teaching notes
The pair is (cos g,sin g). At g=π, the feature vector is(−1,0), whose inner product with the g=0 vector is−1. Individual random-feature similarities can be negative even when the Gaussian population kernel is positive. Monte Carlo averaging brings the estimate toward the expected kernel value. Repeating exactly the same frequency adds no independent approximation information, though changing normalization can change ridge behavior if the penalty is held fixed. This is a useful counterexample to “more columns always mean more information.” The frequency distribution, independence, normalization and actual distinct directions all matter.

## S150 · Worked exercise: a forecast and its cost
### On the slide
σ̂=0.05, f̂=0.12 and A=3 imply w=0.8.
If r=0.01, gross excess payoff is 0.008.
From prior weight 0.3, turnover is 0.5.
At 10 bps, net payoff is 0.0075.
### Teaching notes
The forecasted raw conditional mean is 0.05×0.12=0.006, or 0.6% for that month. The estimated variance is 0.0025. Mean–variance exposure 0.006/(3×0.0025)=0.8 agrees with the standardized formula. Realized gross payoff 0.8×0.01=0.008 is 0.8%, not 0.008%. Trading cost 0.001×0.5=0.0005 is 0.05%, leaving 0.75%. The realized return differs from the forecast mean because noise remains. If the forecast becomes 0.6, the unconstrained weight is 4 and clips to 2, so the relationship between forecast scaling and payoff is no longer linear. Check units at every step.

## S151 · What if there is no noise?
### On the slide
Correctly specified full-column-rank OLS can recover β★ exactly.
A wide minimum-norm fit still discards training-null-space signal.
Misspecification can leave approximation error.
“No noise” alone does not imply zero future error.
### Teaching notes
Set ε=0 in β̂−β★=−(I−Π)β★+X†ε. The second term disappears but the first remains whenever β★ has a component outside the observed row space. In an underparameterized full-column-rank system, Π=I and exact recovery holds. If the true conditional mean is nonlinear but the fitted model is linear, even perfect deterministic labels can be outside the model class. If test inputs occupy only a restricted span, coefficient nonidentifiability may not affect prediction in that distribution. These cases show why you must specify model correctness, rank and test geometry before answering a broad “what if” question.

## S152 · What if we add useless or duplicate features?
### On the slide
Independent noise features may alter interpolation geometry.
Duplicate columns do not add rank.
Repeated columns can still change the norm penalty's effective strength.
New predictive information is a separate property.
### Teaching notes
If one feature x is duplicated K times, a fixed total coefficient θ can be split evenly into K coefficients θ/K. Their squared norm is θ²/K, so ridge penalizes the same function less under the unchanged numerical λ. This is a concrete example where nominal P increases without new information and still changes the estimator. With appropriate scaling and penalty adjustment, equivalent representations can yield equivalent predictions. Independent nuisance directions can spread fitted noise in favorable settings but can also hide signal or worsen conditioning. Thus adding features is not one mathematical operation: it changes the feature span, scale, covariance and regularization geometry in different ways.

## S153 · Why ridge rather than lasso or principal components?
### On the slide
Ridge shrinks continuously and has exact spectral algebra.
Lasso favors sparse coordinate representations.
Principal-component regression truncates directions by input variance.
The appropriate choice depends on signal structure and evaluation.
### Teaching notes
The project uses ridge because it matches the papers, remains stable when P>N and allows transparent analysis of EDF and strong-shrinkage limits. Lasso's ℓ₁ penalty can help if a sparse coefficient representation is plausible, but RFF signal need not be sparse and correlated columns complicate selection. Principal-component regression discards low-variance directions entirely, which can reduce noise but lose tail-aligned signal. A Bayesian anisotropic penalty could encode a richer prior, but introduces additional assumptions and tuning. None of these alternatives is automatically superior. Compare them under a locked chronological protocol and equal tuning effort if extending the project. Their inclusion would answer an additional estimator-comparison question.

## S154 · Why MSE rather than direct Sharpe optimization?
### On the slide
MSE estimates conditional means with a well-defined population target.
Direct Sharpe optimization targets a nonlinear noisy ratio.
Trading costs and constraints can justify a decision-focused objective.
Forecast research and strategy optimization answer related questions.
### Teaching notes
MSE gives a tractable estimator and a clear theory connecting signal, noise and covariance. Directly maximizing an in-sample Sharpe can overfit a small number of returns and exploit denominator noise. It also changes the comparison with the cited papers. If the final goal is investment performance, optimizing a cost-aware utility or differentiable decision loss may be appropriate, but then the method needs its own validation and cannot inherit MSE optimality claims. A useful pipeline first evaluates forecasts, then applies a transparent shared trading rule so economic differences remain interpretable. Later research can compare decision-aware learning under an independently evaluated protocol.

## S155 · Why not use random cross-validation?
### On the slide
A shuffled fold can train on observations later than its validation point.
Persistent predictors create dependence across random folds.
Chronological validation respects the forecasting information order.
Its small validation sample can still make tuning unstable.
### Teaching notes
If the application were predicting exchangeable static observations, random folds might be appropriate. Here the task is to forecast the future from the past. Training on 2009 while validating 2008 evaluates a different information structure from the actual strategy. Temporal gaps or embargoes may be useful when labels or features overlap across periods, but the appropriate gap depends on the data construction. Our monthly one-step target does not justify importing arbitrary embargo rules without analysis. The key is to specify which information is genuinely available at each fold and how much dependence remains. Chronological correctness is necessary for this study, but it does not make a four-month validation block highly informative.

## S156 · Does a nonsignificant result prove no alpha?
### On the slide
No. A wide interval can contain meaningful gains and losses.
Power depends on sample length, dependence and noise.
Formal equivalence needs a prespecified tolerance.
The current evidence limits strong claims in either direction.
### Teaching notes
Suppose a Sharpe-gain interval is[−0.13,0.06]. It does not support a reliable positive gain under that procedure, but it also permits some positive effects. To establish practical equivalence, choose an economic margin before looking at the interval, then use an appropriate equivalence analysis. To claim predictability is universally absent would require a far broader set of information and model classes than we study. Our negative or mixed historical results are informative about this estimator family and dataset. Good research states the smallest conclusion supported by the evidence while preserving what remains unresolved.

## S157 · A compact answer for a learning-theory professor
### On the slide
The interpolator selects the minimum-norm extension of noisy labels.
Its risk separates lost signal and covariance-weighted fitted noise.
A favorable spectrum can preserve signal while making interpolation cheap.
The necessary assumptions must be checked before applying a theorem.
### Teaching notes
A strong oral answer starts with β̂−β★=−(I−Π)β★+X†ε and the conditional prediction-risk formula. Explain the two terms geometrically, then show the exact isotropic calculation as a tractable example. Clarify that isotropic proportional risk need not vanish. Introduce head/tail effective ranks to explain sufficient anisotropic benign regimes, and state their distributional assumptions. Finally explain why historical RFF time series only partially resemble that theory and therefore require empirical controls. This answer demonstrates mathematical understanding without pretending to reproduce a full random-matrix proof from memory.

## S158 · A compact answer for a quantitative researcher
### On the slide
Compare paired losses and net payoffs on identical dates.
Restore the mean and include rolling, expanding and linear benchmarks.
Audit tuning, normalization, costs and random-feature aggregation.
Reserve independent evidence for the final selected protocol.
### Teaching notes
A defensible answer should cite both the close favorable Paper A anchor and the weaker intercept-aware, cost-aware and later-sample results. Explain that a nearly mean-only 12,000-column model cannot be treated as evidence of 12,000 economically active signals. Show the cost and turnover comparison and avoid describing gross standardized payoffs as deployable wealth. Discuss selection uncertainty explicitly: the project explores many specifications and does not claim a multiplicity-adjusted discovery. The contribution is a reproducible diagnostic study identifying which mechanisms drive performance, not a promise of profitable alpha or a universal dismissal of machine learning in finance.

## S159 · Self-study checklist
### On the slide
Can you derive the pseudoinverse fit and explain its null-space bias?
Can you derive ridge filters, total EDF and the mean limit?
Can you distinguish three R² measures and two aggregation estimands?
Can you state what each paper and each experiment actually establishes?
### Teaching notes
If any answer is uncertain, return to the relevant derivation and solve the numerical example without reading its solution. Then change one assumption: add an intercept, rescale a feature, remove noise, move signal into a weak direction or introduce a break. Explain which equation changes and why. For the papers, identify the dependent quantity, asymptotic sequence, penalty rule, benchmark and source version. For historical findings, identify whether the number is gross or net, raw or standardized, seed-average or ensemble, decimal or percent. Mastery means being able to make these distinctions under a new example, not merely remembering the project's headline values.

# Part 17. Reference map

## S160 · Glossary and symbol map
### On the slide
N or T: training observations. P: actual fitted feature count.
G: original predictors. X or S: transformed feature design.
λ or z: mean-SSE ridge penalty. a=Nλ: sum-SSE penalty.
τ²: signal energy. σ²: noise variance. EDF: smoother trace sensitivity.
### Teaching notes
Authors reuse symbols, so translate meanings rather than assuming a shared notation. In our derivations X is an N-by-P design, while Paper A also uses Xₜ for a standardized primitive vector and Sₜ for fitted signals. A's c=P/T corresponds to our γ when discussing the same fitted dimension; under its partial-information setup the fitted ratio iscq. β★ is a true parameter in a declared linear DGP, while β̂ is an estimator. Σ or Ψ denotes population covariance; XᵀX/N is sample covariance. R² requires its benchmark label. Sharpe requires its payoff rule, centering and annualization. HA means historical average, HAC means heteroskedasticity-and-autocorrelation-consistent, and OOS means out of sample.

## S161 · Primary research readings
### On the slide
[A] Kelly, Malamud and Zhou: high-dimensional return prediction.
[B] Guo, Huang, Li and Yu: benign-overfitting reassessment, v1.
[C] Buncic: intercept and aggregation critique, accessible author slides.
Full versions, access status and claims are recorded in the source audit.
### Teaching notes
Read A's model and empirical construction before interpreting its main plots. Then read B's estimator, risk definition and benchmark comparisons, separating its theory from its empirical CV implementation. For C, use the reviewed author slides to understand the documented critique, and obtain the latest lawful full text before citing its detailed latest tables. The current guide's links point to primary sources rather than third-party summaries. The author names, version dates and source-access limitation are part of proper attribution. Our presentation does not claim authorship of those papers or treat third-party reproduction code as authenticated original author code.

## S162 · Mathematical and project references
### On the slide
[H] explains ridgeless linear regression and proportional risk.
[BO] supplies spectral benign-overfitting theory.
[RF] derives random-feature kernel approximation.
The repository records implementations, protocols and executed outputs.
### Teaching notes
Use H for the detailed high-dimensional least-squares setting and careful asymptotic results. Use BO for effective ranks, distributional assumptions and high-probability benign-overfitting statements. Use RF for the kernel approximation construction and approximation guarantees. Our own derivations cover the finite identities most useful for defending the project, while the full source proofs supply technical machinery beyond this beginner-to-advanced course. The project account, mathematical foundations, literature review, reproduction protocol, numerical results and acceptance audit provide traceability. This guide and the editable study deck are learning resources. The short assessed talk should later select a much smaller argument from them.
