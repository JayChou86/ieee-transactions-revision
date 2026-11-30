# IEEE Transactions Revision Methodology & Case Study Reference

This reference documents the complete revision methodology distilled from restructuring and finalizing *Residual-Closed-Loop SAGE–Brent Estimation for Unknown-Order Wideband Underwater Acoustic Channels* for *IEEE Transactions on Wireless Communications* (TWC).

---

## 1. Diagnosis of Common Draft Weaknesses vs. IEEE Transactions Norms

| Draft Weakness | Why Reviewers Flag It | IEEE Transactions Remedy |
|---|---|---|
| **Front-loaded standard metrics in Section II** | Signals a benchmark/competition report when metrics (NMSE, $F_1$, BER) are standard rather than novel | Keep Section II strictly for physical signal modeling + mathematical problem formulation; move metrics to `V-A` |
| **9–10 fragmented top-level sections** | Breaks narrative momentum; leaves 4-line stub subsections and redundant standalone *Discussion* | Consolidate into the canonical **6-section** architecture (`Intro`, `Model & Formulation`, `Proposed Method`, `Theory & Complexity`, `Results`, `Conclusion`) |
| **Scenario-sliced results (`1-D`, `2-D`, `Replay`, `OFDM`)** | Reads like an experiment log instead of hypothesis-driven scientific validation | Group into 3 logical subsections: `Benchmark Comparisons` -> `Mechanism Diagnostics & Ablations` -> `Real Data, System Gains & Runtime` |
| **Sparse 2-D tables & hidden real-data tables** | Wastes double-column space while burying strongest measured-channel evidence in the supplement | Upgrade to 4-D `booktabs` tables (`Subset x Method` by `Category x Metric`); promote key measured-replay tables from supplement to main text |
| **Script-generated figure title bars & cramped 1-col grids** | Matplotlib suptitles/subplot titles clash with IEEE captions; `2x2` plots in `3.5 in` become unreadable | Strip all top titles, put `(a)–(d)` below x-axes, render complex `2x2` plots natively at `7.16 in` (600 DPI) as `figure*` |
| **Missing post-equation paragraph indents** | No blank line after `\end{equation}` suppresses first-line indentation on new paragraphs | Blank line after period-ended equations starting a new sentence; no blank line before `where`/`with` continuations |
| **Stretched vertical gaps in `IEEEbiography`** | `IEEEtran` inserts `plus 1fil` glue above every biography, creating huge voids on partially filled columns | Place `\vfill` at column breaks and `\vfill\newpage` between final two bios for top-aligned two-column symmetry |

---

## 2. Detailed Checklist of All Revisions Executed in the Case Study

### A. Architecture & Section Headings (9 Sections -> 6 Sections)
1. **Section I (`Introduction`)**:
   - Preserved problem chain and related-work taxonomy; corrected citation terminology (`FVB/SVB` = first- and second-order Taylor off-grid variational Bayesian approximations, not "fast/sparse VB").
   - Shortened verbose contribution lead-ins (e.g., `Continuous SAGE--Brent and Adaptive Order Selection:`) and aligned Contribution 3 with the exact order of theoretical and experimental validation.
2. **Section II (`Signal Model and Problem Formulation`)**:
   - `II-A. Continuous Wideband Multipath Model`: retained continuous wideband delay–scale physics, main-lobe widths, NFR, and Fig. 1.
   - `II-B. Known- and Unknown-Order Problem Formulation`: added explicit penalized least-squares objective equation; relocated all 65 lines of evaluation metrics to `V-A`.
3. **Section III (`Proposed RC-SAGE--Brent Estimator`)**:
   - Merged inner continuous refinement and outer closed-loop support management into 4 subsections (`III-A` through `III-D`).
   - Added explicit mathematical definition of self-cancellation energy $J_{\mathrm{own}}$ and verified dimensionless normalization of resolution distance $d_{\min}$.
   - Relocated parameter-baseline stub (`IV-D`) to `V-A`.
4. **Section IV (`Theoretical and Complexity Analysis`)**:
   - Kept Section IV independent because combining curvature–FIM proportionality, near–far detectability (Proposition 1), update monotonicity, and per-cycle complexity gives the estimator rigorous mathematical standing without bloating Section III.
   - Renamed section title to cover complexity explicitly; kept `Update Properties and Complexity` (avoiding unsupported global convergence claims) and moved empirical candidate-selection timing (`0.26171 vs. 0.26155 s`) to `V-D`.
   - Added explicit back-references from Remark 1 and Proposition 1 to bounded Brent intervals, full-domain residual redetection, and the LFM adaptive penalty.
5. **Section V (`Numerical and Experimental Results`)**:
   - `V-A`: unified default parameters, fairness stopping budgets, channel equalization models, relocated metrics, and supplementary pointers (eliminating the unnumbered `\section*{Reproducibility...}` tail).
   - `V-B`: paired Table I (single-path evaluation efficiency + known-order multipath) with 4-D Table II (1-D & 2-D unknown-order across overall 1080 scenes and 240 difficult scenes) and Fig. 3.
   - `V-C`: paired near–far weak-path diagnostics (Fig. 4), $2^3$ factorial module ablation (Fig. 5), and LFM adaptive penalty sensitivity (Fig. 6), absorbing the mechanism synthesis from the deleted *Discussion*.
   - `V-D`: promoted 48-scene measurement-informed replay table (Table III), audited 152,546 UWA Channel Library snapshots + Watermark NOF1_001, presented wideband OFDM BER/NMSE gains (Fig. 7), added unified 1-D/2-D runtime scaling vs. path count $L$ (Table IV), and closed with sparse-model applicability boundaries.
6. **Section VI (`Conclusion`)**:
   - Condensed two repetitive paragraphs into one crisp paragraph; scoped "without requiring prior SNR knowledge" strictly to the LFM residual-adaptive penalty and specified "runtime at higher path counts".

### B. Data, Statistical & Bibliography Integrity Fixes
- **Scenario count audit**: Corrected factorial ablation breakdown to **360 paired scenarios** (180 known-order + 180 unknown-order including **60** noise-only controls, fixing an earlier erroneous 240 noise-control text mention).
- **Speedup ratio precision**: Verified scalar objective evaluation ratios directly from Table I(a): `19,201 / 981 = 19.6x` (1-D) and `1,555,281 / 4,909 = 317x` (2-D, fixing `318x`).
- **Cross-record median vs. extremum**: Clarified that across 152,546 measured snapshots (50 records), per-record median $E_{\mathrm{res}}$ spans `-23.00` to `-2.49 dB` with cross-record median `-9.62 dB` (rather than misreporting `-23.00 dB` as the overall median).
- **Group median vs. paired median**: Documented both the difference between subset medians (`1.55 dB`: `-26.17` vs. `-24.62 dB`) and the median of per-scene paired improvements (`1.90 dB`) in Table III's footnote.
- **dB-axis BER clarity**: Explicitly stated uncoded QPSK BER at 25 dB SNR as $1.16\times 10^{-5}$ (`-49.34 dB` on the $10\log_{10}(\mathrm{BER})$ axis, within `0.13 dB` of ideal CSI).
- **Supplementary rebalancing**: Removed redundant 4-row `Table S1`, promoted old `Table S7` to main `Table III`, expanded `Supplementary Table S4` with the complete 200-scene FVB/SVB fairness study and 24-scene isolated rerun audit, and renumbered `Tables S1–S7` in strict order of main-text citation.
- **Bibliography cleanup**: Verified all 33 references, deleted uncited entries, and standardized repeated-author initials.

### C. Academic Language, Rhetoric & Terminology Refinements
1. **Mechanism-Driven Verbs Instead of Promotional Adjectives**:
   - Eliminated hype words (`novel`, `remarkable`, `powerful`, `universal`) in favor of exact operational verbs (`formulate`, `couple`, `isolate`, `revise`, `bound`, `suppress`, `curb`).
   - Replaced superficial "X outperforms Y" descriptions with causal failure diagnosis (e.g., explaining that at high SNR, uncancelled off-grid sidelobes exceed $\gamma_r$ and cause *support lock-in* in forward-only NOMP that local Newton steps cannot undo without bidirectional pruning).
2. **Hypothesis -> Scoped Contrast -> Mechanistic Takeaway Paragraphs**:
   - Structured every Section V paragraph around a three-step arc:
     - *Opening hypothesis hook*: `To test whether off-grid Brent refinement curbs quantization floors and multipath compounding, Table I summarizes...`
     - *Scoped quantitative evidence*: anchor numbers always paired with SNR/$L$ regime, baseline value, unit, and scenario subset (`1080 overall` vs. `240 difficult`).
     - *Closing causal synthesis*: `Keeping a compact active support inside the loop thus simultaneously improves accuracy and runtime.`
3. **Strict Claim Scoping & Honest Trade-Off Reporting**:
   - Scoped `without requiring prior SNR knowledge` specifically to the LFM observable residual-adaptive penalty rather than all algorithm thresholds.
   - Scoped runtime speedups to `higher path counts` ($L\ge 3$ in 1-D, $L\ge 5$ in 2-D) while explicitly stating fixed coarse-grid overhead at $L\le 2$ and the slight LFM delay–scale RMSE/runtime trade-off against strengthened NOMP on Table III.
   - Distinguished `measurement-informed 2-D replay` (measured multipath geometry + exact injected Doppler-scale truth) from raw sea-trial impulse-response fitting (`UWA Channel Library` and `Watermark NOF1_001`).
   - Used `CFAR-type threshold` (avoiding finite-sample exact-CFAR overclaims) and `Update Properties` / `monotonically nonincreasing` conditional LS objective (avoiding global nonconvex convergence overclaims).
4. **Calibrated Critique of Prior Art & External Adaptations**:
   - Grouped related work by estimation paradigm and used scoped qualifiers (`primarily governs`, `under forward-only admission`) rather than sweeping negations.
   - Framed the FVB/SVB experiment accurately as a `sample-domain implementation study under a shared 15 s deadline` (Supplementary Table S4) rather than claiming unconditional superiority over the cited authors' native delay–scale setup.
5. **Terminology Uniqueness, Sentence Splitting & Mathematical Grammar**:
   - Locked distinct names across text, tables, and legends: `SAGE--Brent` (fixed-order continuous refinement) vs. `RC-SAGE--Brent` (full closed loop); `cancellation residual` (single-path mismatch residual) vs. `observation residual` (global active residual); mapped figure legend `Gated rescue` explicitly to the known-order `weakest-path replacement diagnostic`.
   - Split overloaded multi-claim sentences (e.g., separating LFM order-accuracy sensitivity in `V-C` from paired QPSK equalization Wilcoxon testing in `V-D` and FVB/SVB pointer in `V-B`).
   - Replaced bare `This` sentence openers with concrete noun phrases (`This subtraction`, `This cancellation residual`), eliminated repetitive `However/Moreover` chains, punctuated every displayed equation as part of its host English sentence, and copyedited author biographies for tense, articles, Title Case awards, and official society acronyms (`ASC` vs. `ASA`).

### D. Visual, Typographic & Submission Package Polish
- **Programmatic visualization hygiene**: Re-rendered `fig01`, `fig07`, `fig08`, `fig10` from frozen JSON specs at 600 DPI with zero top titles, dual-channel colorblind/grayscale safety (distinct markers `s, o, ^, v, D, X` + bar hatches `/`, `\`, `.`, `-`), collision-scored frameless legends, and unlettered zoom insets; stripped top titles from `fig15` and `fig16` and added bottom `(a)`, `(b)` labels.
- **Double-column sizing & column balance**: Sized `Fig. 4` (`fig07`) and `Fig. 5` (`fig08`) as native `7.16 in` double-column `figure*` (`0.95\textwidth`) and `Fig. 6` / `Fig. 7` at `0.84\textwidth`, eliminating both cramped single-column text and stretched column gaps (`0 Overfull/Underfull \hbox`, clean page breaks across all 13 pages).
- **Preprint consolidation & honest counterexamples**: Compressed the 31-page arXiv preprint (`arXiv:2611.13699`) into a self-contained 13-page TWC manuscript + 4-page Supplementary Material (`Tables S1–S7`) while deliberately preserving boundary/negative findings (1-D near–far budget saturation at 25–30 dB NFR, LFM adaptive penalty's `-32.51` vs. `-35.00 dB` NMSE trade-off, and strengthened NOMP's slight LFM delay/scale RMSE edge).
- **Chinese-to-English de-Chinglish calibration**: Standardized idiomatic IEEE signal-processing translations across drafts (`消除残差 -> cancellation residual`, `全域重检 -> full-domain residual redetection`, `伪峰/伪径 -> spurious peaks/paths`, `占槽锁死 -> support lock-in`, `模糊脊 -> ambiguity ridge`, `半实测重放 -> measurement-informed replay`).
- **Metadata & upload archive verification**: Standardized Page-1 funding `\thanks` grants, aligned and copyedited all four `IEEEbiography` entries with portrait photos on Pages 12–13, generated a ~190-word IEEE TWC Cover Letter with neutral one-line arXiv disclosure, removed stale intermediate PDFs and unreferenced assets from upload zips, and verified `TWC_LaTeX_Source.zip` via isolated two-pass `pdflatex` (no `bibtex`) PDF eXpress simulation.
