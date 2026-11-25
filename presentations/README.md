# Mathematical self-study presentation

The live presentation has **162 slides in 17 parts**, with full teaching notes, 14 editable charts and 3 editable tables. It is a study course rather than the short assessed presentation.

The complete manuscript is [DOUBLE_DESCENT_STUDY_GUIDE.md](../DOUBLE_DESCENT_STUDY_GUIDE.md). Its lesson IDs match slide numbers. Read the teaching notes for derivations, assumptions, intuitions, counterexamples and source references. The broader execution record is [PROJECT_WORK_AND_FINDINGS.md](../PROJECT_WORK_AND_FINDINGS.md).

The presentation covers probability and linear algebra prerequisites, minimum-norm regression, exact Gaussian double-descent risk, ridge and intercepts, effective degrees of freedom, generalization and benign spectra, Fourier features, the three research sources, the financial pipeline, economic objectives, dependence-aware inference, all seven synthetic mechanisms, historical findings, limitations and worked exercises.

Paper C's October 2025 author slides and accessible extracts were reviewed. Its latest March 2026 full text remains unread. The full random-matrix proofs from the primary papers are summarized with their assumptions rather than claimed as independently established here. Historical findings remain conditional and exploratory.

## Editable sources

- `study_deck.json` contains slide copy, full notes, references and chapter assignments.
- `study_evidence.json` contains literal data for the native charts and tables, with metric labels and captions.
- `build_study_source.py` regenerates slide content from the manuscript.
- `study_evidence.py` records the chart and table values from the executed project results.
- `author_study_deck.js` contains the native Artifact Session authoring functions. It runs in the connected presentation session, not as a standalone Node application.
- `study_manifest.json` identifies the live artifact and source hashes.

Regenerate the source JSON from the project root with:

```bash
python3 presentations/build_study_source.py
python3 presentations/study_evidence.py
```

The manuscript is the main editing source. The current live deck already contains the completed presentation. Re-running the authoring functions without clearing or selecting a range would append slides, so those functions should be used deliberately in a connected editing session.
