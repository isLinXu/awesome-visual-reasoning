# Visual Reasoning Roadmap — arXiv LaTeX Manuscript

This directory contains the arXiv-ready LaTeX source for:

> **Visual Reasoning in Foundation Models: A Unified Decision-Theoretic Framework, Empirical Analysis, and Research Roadmap**

All mathematical propositions, empirical statistical tests ($\chi^2$, Cramér's $V$, HHI, Gini, CMGR), vector figures, comparative tables, and the 186-entry pure-ASCII BibTeX bibliography (`references.bib`) are verified directly against the repository's tracked corpus (`docs/*.md`, `data/papers.json`, `data/repos.json`, `config/taxonomy.yml`) covering 1,039 verified papers (48 foundational 2023--2025 milestones + 991 continuously indexed 2026 preprints) and 127 open-source repositories.

## Structure

```text
paper/
├── main.tex                          # Journal-grade arXiv LaTeX entry point (newtxtext/newtxmath + fancyhdr)
├── references.bib                    # 186 verified pure-ASCII BibTeX entries
├── sections/
│   ├── 01_introduction.tex           # Problem motivation, linguistic prior dominance & contributions
│   ├── 02_unified_framework.tex      # Definitions 2.1–2.2, Remark 2.1 & Running Example
│   ├── 03_empirical_landscape.tex    # Complete-month CMGR, chi-square, HHI/Gini & Threats to Validity
│   ├── 04_multimodal_foundations.tex # Proposition 4.1 (RLVR Credit Imbalance) + grounded post-training
│   ├── 05_latent_reasoning.tex       # Proposition 5.1 (Quantization-Collapse Dilemma), 6 lineages & VLA
│   ├── 06_agentic_vision.tex         # Expected Value of Sample Info, duality, GUI/CUA & safety
│   ├── 07_video_reasoning.tex        # Proposition 7.1 (Compression Error Floor) + dual-system video
│   ├── 08_efficient_reasoning.tex    # Proposition 8.1 (Overthinking & Stopping Rule) + 3D scaling
│   ├── 09_benchmarks_evaluation.tex  # 15-benchmark audit, empirical leaderboard & 4-pillar standard
│   ├── 10_roadmap_conclusion.tex     # Convergence axes, 2026–2028+ roadmap, 6 open problems & conclusion
│   └── A_methodology.tex             # Appendix: Corpus acquisition, 3-stage gate & sensitivity table
├── figures/
│   ├── fig_architecture.tex          # TikZ: Unified decision-theoretic architecture
│   ├── fig_computational_graph.tex   # TikZ: Five-paradigm computational graph anchored to Propositions
│   ├── fig_bibliometrics.tex         # PGFPlots: Monthly volume + arXiv disciplinary stratification
│   ├── fig_ecosystem_metrics.tex     # PGFPlots: Paper vs. Star HHI + public code-link rates
│   ├── fig_pre_encoder.tex           # TikZ: Front-end encoder geometry & AnyRes boundary fragmentation
│   ├── fig_data_flywheel.tex         # TikZ: Programmatic counterfactual flywheel & 3 verifier kernels
│   ├── fig_operators.tex             # TikZ: RLVR advantage operators & 3-gen visual token pruning
│   └── fig_roadmap.tex               # TikZ: Three-horizon 2026–2028+ research roadmap
└── scripts/
    ├── build_bib.py                  # Regenerates references.bib & audits LaTeX integrity
    ├── audit_sample_100.csv          # Track-stratified 100-paper manual audit template (seed=42)
    └── eval_audit.py                 # Computes accuracy, Macro-F1, Cohen's kappa & margin diagnostics
```

## Compilation & Verification

```bash
# Audit citations, labels, inputs, environments, and pure-ASCII pdflatex compatibility
python3 paper/scripts/build_bib.py --check

# Compute deterministic score-margin diagnostics (or human agreement metrics once CSV is filled)
python3 paper/scripts/eval_audit.py

# Compile locally (TeX Live / MacTeX)
cd paper && pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex
```

For Overleaf or arXiv submission, upload the pre-packaged `vision-reasoning-roadmap.zip` at the repository root (compiled cleanly with `pdfLaTeX`).
