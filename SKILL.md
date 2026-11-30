---
name: ieee-transactions-revision
description: >-
  End-to-end methodology and automated audit workflow for restructuring,
  polishing, and finalizing IEEE Transactions (TWC, JSAC, TSP, TVT, JOE) LaTeX
  manuscripts, supplementary materials, figures, multi-dimensional tables,
  author biographies, and cover letters. Activate this skill whenever the user
  asks to revise, restructure, audit, polish, format, or prepare an IEEE
  journal paper or submission package.
---

# IEEE Transactions Manuscript Revision & Finalization Skill

Follow this 10-stage methodology when revising an IEEE Transactions LaTeX manuscript (e.g., IEEE TWC, JSAC, TSP, TVT). For detailed rationale and concrete before/after patterns, read [revision-methodology-and-case-study.md](./references/revision-methodology-and-case-study.md).

## Core Guardrails

1. **Workspace Isolation**: Create a dedicated output directory (e.g., `output/<venue>_revised_YYYY-MM-DD/`) rather than overwriting frozen submission archives or raw figure/data folders.
2. **Diagnostic Triage Before Editing**: Critically audit meeting notes, external review comments, or AI-generated plans against target-journal conventions and raw codebase artifacts before executing edits (e.g., reject section merges that create bloated hybrid sections; never copy canned template prose verbatim).
3. **Respect Locked Regions & Counterexamples**: Never alter the Title, Abstract, or core mathematical claims unless explicitly instructed. When compressing a long arXiv preprint into a 12–13 page journal manuscript, retain unfavorable boundary results and counterexamples that define the method's honest operating envelope.
4. **Ground Every Number in Raw Artifacts**: Cross-check all metrics, scenario counts, speedups, p-values, and medians against raw CSV/JSON outputs before editing prose or tables.

---

## Stage-by-Stage Procedure

### Stage 1: Macro-Structural Consolidation (Target 6 Top-Level Sections)
Eliminate fragmented 9–10 section drafts and computer-science-style front-loaded metric catalogs:
- **I. Introduction**: Problem chain -> categorized related work -> closed-loop/core idea -> 3 concise contribution bullets (keep bold lead-in titles to 3–6 words).
- **II. Signal Model and Problem Formulation**: Physical signal model (`II-A`) + formal mathematical optimization problem (`II-B`). **Move all standard evaluation metrics** (NMSE, $F_1$, BER, RMSE) out of Section II into `V-A`.
- **III. Proposed Method**: Merge split inner/outer algorithm sections into one cohesive section with at most **4 orthogonal subsections** (including workflow diagram and `Algorithm 1`). Move 2–4 line parameter-default stubs into `V-A`.
- **IV. Theoretical and Complexity Analysis**: Keep independent when combining propositions/identities with update properties and complexity (`Theoretical and Complexity Analysis`). Explicitly link each proposition/remark back to specific algorithm operators in Section III. Do not overclaim local monotonic decrease as global convergence; move empirical wall-clock timings to Section V.
- **V. Numerical and Experimental Results**: Absorb standalone *Experimental Setup*, *Discussion*, and unnumbered *Reproducibility* tail sections. Organize **by argumentative progression rather than isolated test scenarios**:
  - `V-A. Experimental Setup and Evaluation Metrics` (baselines, fairness budgets, relocated metrics, supplementary index)
  - `V-B. Benchmark Comparisons` (controlled accuracy & scaling vs. baselines)
  - `V-C. Mechanism Diagnostics and Module Ablations` (why it works: theoretical verification, factorial ablations, hyperparameter sensitivity)
  - `V-D. Real-World Validation, System-Level Gains, and Runtime` (measured data, communication/BER gains, runtime scaling, practical applicability limits)
- **VI. Conclusion**: Compress into **one tight paragraph** (problem -> mechanism -> theoretical & empirical evidence -> scope boundary & future work). Strictly scope conditional claims (e.g., specify which module is SNR-free).

### Stage 2: Multi-Dimensional Tables & Supplementary Rebalancing
- Replace sparse 2-D summary tables with **3-D/4-D hierarchical tables** (`Dimension/Subset x Method` rows vs. `Regime/Category x Metric` columns using `booktabs` `\toprule`, `\cmidrule(lr)`, `\midrule`, `\bottomrule`, and `\tabular*` spanning `\textwidth` or `\columnwidth`).
- Backfill missing baseline/subset cells directly from raw experiment logs so comparisons are symmetric.
- **Promote** pivotal real-data tables from Supplementary Material into the main text; **demote** implementation-specific secondary studies to Supplementary Material with a one-sentence pointer; **delete** trivial 4-line config tables already stated in prose.

### Stage 3: Referee-Level Numerical, Statistical & Bibliography Audit
- Resolve statistical ambiguities explicitly in both prose and table footnotes (e.g., *difference of group medians* vs. *median of per-scene paired differences*; linear metric vs. $10\log_{10}(\cdot)$ dB axis).
- Verify baseline terminology and acronyms against original cited papers.
- Prune uncited `.bib` entries and unify author middle initials across multi-paper citations of the same first author.

### Stage 4: Academic Language, Rhetoric & Claim Calibration
Enforce IEEE signal-processing and communications prose conventions at sentence and paragraph levels:
- **Mechanism Verbs over Promotional Hype**: Eliminate empty adjectives (`novel`, `remarkable`, `powerful`, `dramatic`, `universal`, unsupported `superior`). Drive sentences with precise technical verbs (`formulate`, `derive`, `couple`, `isolate`, `revise`, `bound`, `suppress`, `curb`, `validate`). Never stop at "outperforms baselines" or read table rows aloud; state **which physical regime triggers baseline failure and which mechanism blocks it**.
- **3-Part Experimental Paragraph Micro-Structure**: Build each result paragraph as:
  1. *Hypothesis hook*: `To test whether [mechanism] curbs [failure mode], Table/Fig. X evaluates...` (avoid flat `Fig. X shows...` openers);
  2. *Scoped quantitative contrast*: cite only decision-changing numbers paired with their SNR/$L$ condition, baseline, unit, and sample scope;
  3. *Mechanistic closure*: close with one causal takeaway (`Suppressing ... thus prevents ...`) tying data back to theory/design.
- **Tight Claim Scoping & Trade-Off Honesty**: Place scope qualifiers directly beside claims rather than in late disclaimers (e.g., scope SNR-free claims to the specific module; scope runtime speedups to $L\ge 3$ while acknowledging small-$L$ grid overhead; call hybrid evaluations `measurement-informed replay` rather than real sea-trial Doppler truth; use `CFAR-type threshold` and `monotonically nonincreasing` conditional updates rather than exact finite-sample CFAR or global nonconvex convergence).
- **Calibrated Related-Work Critique**: Group prior art by estimation paradigm using the 4-step pattern (*target problem -> representative mechanism -> missing control link under our setting -> failure consequence*). Use hedged qualifiers (`primarily`, `typically`, `under forward-only admission`) instead of sweeping negations (`cannot handle`).
- **Terminology Uniqueness, De-Chinglish & Sentence Hygiene**: Lock one canonical term per concept (`cancellation residual` vs. `observation residual`; standalone `SAGE--Brent` vs. closed-loop `RC-SAGE--Brent`; align figure legend names like `Gated rescue` with prose definitions). Eliminate literal Chinese-to-English calques (use `cancellation residual`, `residual redetection`, `spurious peaks`, `support lock-in`, `ambiguity ridge`, `measurement-informed replay`). Replace bare `This` subjects with explicit noun phrases (`This subtraction`, `This coupling`), avoid consecutive `However/Moreover/Furthermore` openers, split overloaded multi-topic sentences, and treat equations as punctuated clauses inside English sentences.

### Stage 5: Monotonic Numbering & Cross-File Synchronization
- Remove all hardcoded `\tag{...}`; rely exclusively on LaTeX auto-numbering and `\label`/`\eqref`.
- Enforce strictly ascending first-mention order in main prose for `Fig. 1..N`, `Table I..M`, and `Supplementary Table S1..SK`. Update all cross-references inside `supplement.tex` whenever main figures/tables move.

### Stage 6: Publication-Grade Figures & Caption De-Redundancy
- **Strip all top suptitles and subplot title bars** from figures; place clean `(a)`, `(b)`, ... labels centered below each x-axis. Do not assign panel letters to zoom insets.
- **Dual-Channel Grayscale/Colorblind Encoding**: Pair a colorblind-safe palette with distinct curve markers (`s, o, ^, v, D, X`) and bar hatches (`/`, `\`, `.`, `-`) so monochrome prints remain unambiguous. Place frameless legends in collision-scored empty quadrants.
- Render multi-panel diagnostic/ablation figures (`2x2`) at **native double-column width (`7.16 in`, 600 DPI)** and typeset as `figure*` (`0.84–0.95\textwidth`) with 8–9 pt fonts and horizontal x-tick labels where space permits.
- Trim figure captions by removing text that merely repeats axis titles, legend entries, or tolerances already defined in equations.

### Stage 7: IEEEtran Micro-Typography & Page-Top Float Discipline
- Place **every** figure and table strictly at the top of the page (`[!t]`); never use `[!b]` or `[h]`. Eliminate stretched column gaps (`Underfull \vbox`) and orphan reference headers by tuning跨栏 figure width ratios (`0.84–0.96\textwidth`).
- Leave a **blank line** after period-terminated `\end{equation}` blocks when starting a new sentence/paragraph (enforcing first-line indent); omit the blank line before lowercase clause continuations (`where`, `with`, `whose`).
- Enable `\usepackage{microtype}`, convert Unicode `—`/`’` to ASCII `---`/`'`, use `\mathbf{...}` (not `\textbf{\(...\)}`) for bold math in tables, and verify zero `Overfull/Underfull \hbox`.

### Stage 8: Author Metadata, Funding & Biographies
- Place funding grants in the first `\thanks{...}` (with italicized corresponding authors) before affiliation `\thanks{...}` blocks.
- Order `\begin{IEEEbiography}` blocks strictly identical to the Page-1 `\author{...}` byline. Standardize tense, society acronyms, and award capitalization. Insert `\vfill` / `\vfill\newpage` between final biographies so the last page aligns symmetrically at the top of both columns within the 13-page IEEE Transactions ceiling.

### Stage 9: Preprint Disclosure & Concise Cover Letter
- Do **not** cite or footnote the manuscript's own arXiv preprint inside `main.tex` when Supplementary Material already makes the submission self-contained.
- Disclose the arXiv identifier and URL in **one neutral sentence** in the Cover Letter (omit preprint page/figure counts and never label the journal submission a "streamlined/condensed version"). Keep the entire Cover Letter around 180–220 words, and remind the author to add the mandatory IEEE submission notice on arXiv upon submission.

### Stage 10: Submission Package Hygiene & PDF eXpress Verification
- Remove stale intermediate PDFs (`_v2`, `_v3`) from `01_Manuscript_PDF/`.
- Ensure `03_LaTeX_Source/` includes prebuilt `main.bbl`, `IEEEtran.cls`, `IEEEtran.bst`, and **only** referenced figure and biography image files.
- Build `04_Archives_For_Upload/TWC_LaTeX_Source.zip` (excluding `.aux/.log/.out/.pdf` and unreferenced assets) and **test-compile it in an isolated temp folder using two `pdflatex` passes without `bibtex`** (mirroring IEEE PDF eXpress / ScholarOne).
- Build `04_Archives_For_Upload/TWC_Figures_600dpi.zip` with figures renamed `Fig1..FigN` in exact **revised** appearance order, alongside an updated `SUBMISSION_CHECKLIST.md`.

---

## Automated Verification Step

Always run the bundled audit script after editing `main.tex` and compiling `main.pdf`, then visually inspect rendered page PNGs (`fitz` / PyMuPDF) for figure/legend/biography layout:

```powershell
python .agents/skills/ieee-transactions-revision/scripts/audit_ieee_latex.py <path/to/main.tex> --supplement <path/to/supplement.tex>
python .agents/skills/ieee-transactions-revision/scripts/package_submission.py <path/to/submission_root>
```
