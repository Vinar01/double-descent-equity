# Source and data access audit

Audit date: 18 November 2026 (Asia/Kolkata). This file records access and inspection, not successful numerical replication. Full texts, raw data, and inspected external code are excluded from version control. No external implementation was copied into this project's implementation.

## Paper B and its author repository

Guo, Huang, Li, and Yu, **(Mis)Understanding Benign Overfitting in Equity Return Prediction**, arXiv:2608.23761v1, submitted 24 August 2026. [Abstract/version history](https://arxiv.org/abs/2608.23761v1), [full HTML including Appendices A–C](https://arxiv.org/html/2608.23761v1), [PDF](https://arxiv.org/pdf/2608.23761v1). The full main text and appendices were read. Local research copies are under `artifacts/sources/`. The arXiv landing page identifies the nonexclusive arXiv distribution license; no permissive reuse license for republishing the full paper was inferred.

The paper links [Jiawei98/BenignOverfitting](https://github.com/Jiawei98/BenignOverfitting). Inspected commit: `8dacdb79b48d7c24ec8c8fd0e79c7fd216e21259`. The public tree contains MATLAB code and `GYdata.mat`, but no LICENSE file. Treat code access as permission to inspect, not a license to repackage. Inspection used a temporary download, not an execution of the MATLAB pipeline. Exact file hashes are in `data/metadata/repository_inspection_hashes.json`.

Inspected files include the fixed and CV drivers, `rff.m`, `rff_cv.m`, `get_beta_manual.m`, `volstdbwd.m`, fixed/CV table scripts, `kernel.m`, the double-descent plotting script, and bootstrap functions/drivers. Findings that affect reproduction:

- Main CV uses one chronological validation observation, 100 log-spaced penalties from `1e-9` to `1e9`, windows 12/60/120, and seeds 1–100. Fixed penalties are `0, 1, 10, 100, 1000, 10000, 1e9`.
- The fixed feature grid rounds 100 logarithmically spaced values from 2 to 12,000, then constructs `2*floor(P/2)` features. An odd nominal value therefore differs from the actual fitted dimension. Record actual dimension when calculating complexity.
- The paper writes normalized sine/cosine features; code omits the global normalization and divides each column by its training standard deviation plus `1e-6`. The global factor would cancel without that numerical offset; it should not be assumed exactly immaterial with the offset.
- Solver-reported EDF counts slopes only, whereas manuscript equation (11) includes an additional intercept degree of freedom. The implementation here reports both slope and total EDF explicitly.
- The source solver forms a Gram eigendecomposition and inverse square roots before truncating small eigenvalues. This can be fragile for centered rank-deficient matrices. Use independently implemented stable SVD/dual methods and document tolerances.
- Table scripts apply a turnover rate `0.0025`, using `(1-cost)*(1+w*Y)-1`, while the main paper's stated portfolio equation is the gross product `w*Y`. Preserve this distinction when comparing tables.
- `Bootstrap/run_rff_cv_boot_par.m` calls `rff_cv_boot3`, absent from the pinned public tree. The available function is `rff_cv_boot`. The bootstrap grid also differs from the main CV grid. Consequently the unmodified public bootstrap driver is incomplete; no successful reproduction of its bootstrap tables is claimed.
- Read the mathematical caveats in [paper_b_notes.md](paper_b_notes.md), especially rank-correct EDF, the nonzero-signal risk expression, and the difference between IID CV asymptotics and the actual time-series validation rule.

## Requested third-party reproduction

[Rishik-J/VoC-Complexity-Experiment](https://github.com/Rishik-J/VoC-Complexity-Experiment) is a fork of `zivmi/voc_reproduction`, not established as author-maintained KMZ code. Inspected default-branch commit: `117e440ef2b213aa7aad67a86541070847874d3b`. Repository metadata and the tree are saved under `data/metadata/third_party_*`. Its LICENSE is MIT, copyright 2022 `as42`; the license notice must accompany substantial software reuse. This project's implementation is independent, so no code was imported.

The inspected Python code constructs paired Gaussian random projections with bandwidth 2, fits through the origin, divides RFF columns by training sample standard deviation, and uses primal SVD for smaller designs and a dual Gram method when `P>T`. The following are inspection findings, not demonstrated explanations of its published charts:

- `visualize.py` computes `1-Var(forecast_errors)/Var(realized_returns)`, a different quantity from historical-average benchmark SSE R².
- It averages per-seed Sharpe ratios and per-seed alpha t-statistics, instead of first forming an ensemble strategy. Its alpha fit uses ordinary OLS standard errors, not HAC.
- Aggregation divides by `to_seed`, which equals the number of draws only when the first seed is 1.
- The rolling routine skips `t<=T`, so the first otherwise eligible forecast is omitted.
- The preprocessing notes acknowledge an additional inflation lag and a book-to-market vintage mismatch. Its claims that other variables match an earlier author data file have not been accepted as independent verification here.
- `original_voc_code/readme.md` says its included MATLAB functions were copied from the original supplement and gives the [Wiley replication-code URL](https://onlinelibrary.wiley.com/action/downloadSupplement?doi=10.1111%2Fjofi.13298&file=jofi13298-sup-0002-ReplicationCode.zip). A third-party MIT label should not be assumed to resolve rights for every embedded upstream file or dataset.

## Official Goyal dataset

The [official Amit Goyal page](https://sites.google.com/view/agoyal145) currently links the updated original GW predictor workbook through 2025: [PredictorData2025.xlsx](https://docs.google.com/spreadsheets/d/1qwpl2R_DNujpU5YUkk8lacP1tTeMb9iJ/edit). The tested [XLSX export URL](https://docs.google.com/spreadsheets/d/1qwpl2R_DNujpU5YUkk8lacP1tTeMb9iJ/export?format=xlsx) downloaded successfully. Local file: `data/raw/PredictorData2025.xlsx`; 485,064 bytes; SHA-256 `8d210b779442a5a9206702060aac67c1de4283186c0f167ebdb4488d149be872`. The manifest records retrieval time, URL, schema, and nonmissing coverage: `data/metadata/goyal_2025_manifest.json`.

Direct workbook inspection found:

| Sheet | Rows | Columns | Coverage |
|---|---:|---:|---|
| Monthly | 1,860 | 18 | 187101–202512 |
| Quarterly | 620 | 22 | 18711–20254 |
| Annual | 155 | 21 | 1871–2025 |

Monthly headers are exactly `yyyymm, Index, D12, E12, b/m, tbl, AAA, BAA, lty, ntis, Rfree, infl, ltr, corpr, svar, csp, CRSP_SPvw, CRSP_SPvwx`. Early dates have missing predictors; the workbook start date is not the model's usable sample start. `CRSP_SPvw` includes dividends and `CRSP_SPvwx` excludes them. `tbl` is an annualized predictor yield; use monthly `Rfree` to construct the monthly excess return. The homepage explicitly notes that from 2022 `lty` comes from FRED and `ltr/corpr` from Bloomberg indices. The official page separately links a larger GW/GWZ 2025 workbook and zipped CSV release; those are not silently substituted for this inspected 18-column monthly sheet.

No explicit dataset redistribution license was found on the inspected homepage or workbook. Google page JavaScript license notices concern Google software, not the financial observations. Raw source data are locally available but excluded from the portfolio repository. Retain attribution and a downloader/provenance manifest; do not present a third-party software license as a dataset license.

The author B repository's `GYdata.mat` was also inspected locally. It contains 1,128 targets dated 192701–202012 and 14 already-lagged predictors. Comparing it with equivalent transformations of the official 2025 workbook establishes material vintage differences, documented in `data/metadata/b_vintage_comparison.json`. For example, book-to-market differs in 45 observations at absolute tolerance `1e-8`; monthly excess return differs in 39. Truncating a current workbook at 2020 therefore does **not** recreate that vintage exactly.

The GYdata inflation column matches the workbook's preceding month inflation, just like the other predictors. It does not exhibit an additional publication lag relative to the forecast-origin month. The paper's description of a reporting lag therefore needs explicit interpretation. A strict implementable protocol should add the appropriate publication delay and label that variant separately from source alignment. Updated historical data also do not establish true point-in-time availability of earnings, dividends, or other subsequently revised series.

## Access limitations

Sandboxed direct network calls initially failed DNS resolution. Authorized public downloads subsequently succeeded. GitHub's unauthenticated API eventually returned 403 rate-limit errors; its public pinned archive allowed completion of the B code inspection. No credentials, restricted databases, or paywall bypasses were used. These transient access errors are not claims that the underlying sources are unavailable. Outstanding exact-replication limitations are the public bootstrap driver's missing function, source-vintage differences, code/manuscript choices described above, and the absence of reconstructed point-in-time data.

## Paper A and Paper C full-text audit

The detailed versioned A/C review, primary URLs, rights and methodological differences are in [literature_review.md](literature_review.md); the independently checkable A/B/C comparison is in [paper_comparison.md](paper_comparison.md). Downloaded A/C source-file byte counts, SHA-256 hashes and URLs are recorded in `data/metadata/paper_ac_sources.json`. Local originals and extracted text remain under ignored `artifacts/sources/`.

**A:** The complete Journal of Finance article (45 PDF pages; journal pp. 459–503) was obtained from its Yale economics mirror, and the NBER working-paper PDF (116 pages including its older Internet Appendix) was obtained directly. The journal article states CC BY-NC-ND. Wiley's exact final Internet Appendix and Replication Code download links returned HTTP 403; the article's reference to them was verified on its supporting-information page. An apparent public archive mirror, `Explorer-cc/jofi13298-sup-0002-replicationcode`, was downloaded for inspection. Its MATLAB choices agree with the principal article conventions, but the mirror has not been authenticated against the inaccessible official archive. It contains no standalone software license. This project independently implements the mathematics; it does not redistribute or relicense the mirror code or its datasets. The working-paper appendix must not be described as an authenticated final-journal supplement.

**C:** The user-supplied Aalto August 2025 PDF URL returned HTTP 404. The author's homepage now identifies a March 2026 version and links SSRN. SSRN's record identifies 116 pages and a25March 2026 revision, but full-text endpoints returned HTTP 403. Consequently **the latest full paper has not been read**, and acceptance of a complete three-paper full-text audit remains incomplete. The author's homepage-linked full slides were downloaded lawfully from their public Google Drive link; the deck identifies 22 October 2025. Those slides and accessible indexed August 2025 extracts document the central intercept/aggregation critique. They do not verify every claim, simulation or supplement of the latest revision. The SSRN record states all rights reserved/no reuse without permission; source slides/extracts are kept local and no published figures are copied. A lawful accessible full paper must be acquired and checked before claiming exact latest-version Buncic replication.
