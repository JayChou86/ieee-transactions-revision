# ieee-transactions-revision

An end-to-end **Agent Skill** (compatible with **Google Antigravity**, **Claude Code**, **Codex**, and **Cursor**) and **automated LaTeX QA toolkit** for restructuring, copyediting, auditing, and packaging **IEEE Transactions** (`IEEEtran`) manuscripts (e.g., *IEEE TWC*, *JSAC*, *TSP*, *TVT*, *JOE*).

---

## Features

1. **10-Stage IEEE Transactions Revision Methodology** (`SKILL.md` + `references/`)
   - **Stage 1 — Macro-Structural Consolidation**: Compresses fragmented 9–10 section drafts into the canonical 6-section IEEE Transactions architecture (`Introduction` → `Signal Model & Problem Formulation` → `Proposed Method` → `Theoretical & Complexity Analysis` → `Numerical & Experimental Results` → `Conclusion`), relocating front-loaded standard evaluation metrics to `V-A`.
   - **Stage 2 — High-Density 3-D/4-D Tables & Supplement Rebalancing**: Upgrades sparse 2-D tables into hierarchical `booktabs` multi-dimensional tables and rebalances main vs. supplementary evidence without dangling references.
   - **Stage 3 — Referee-Level Numerical & Statistical Audit**: Cross-checks prose claims against raw CSV/JSON artifacts, separates *difference of group medians* from *median of paired differences*, and audits `.bib` hygiene.
   - **Stage 4 — IEEE Academic Prose, Rhetoric & Claim Calibration**: Replaces promotional adjectives (`novel`, `remarkable`, `dramatic`) with mechanism verbs, enforces the *Hypothesis Hook → Scoped Contrast → Mechanistic Closure* paragraph structure, scopes claims beside evidence, and eliminates Chinese-to-English literal calques (*De-Chinglish*).
   - **Stage 5 — Strict Monotonic Numbering**: Eliminates hardcoded `\tag{...}` and enforces ascending first-mention order across `Fig. 1..N`, `Table I..M`, and `Supplementary Table S1..SK`.
   - **Stage 6 — Publication-Grade Scientific Figures**: Strips script-generated top title bars, places `(a), (b)` labels below x-axes, enforces dual-channel colorblind/grayscale safety (markers + hatches), and renders multi-panel diagnostics natively at double-column width (`7.16 in`, 600 DPI).
   - **Stage 7 — `IEEEtran` Micro-Typography & `[!t]` Float Discipline**: Keeps all floats strictly top-placed (`[!t]`), restores post-equation paragraph first-line indents, enables `microtype`, and clears `Overfull/Underfull \hbox` warnings.
   - **Stage 8 — Author Metadata, Funding & Balanced Biographies**: Formats `\thanks` grants, aligns `IEEEbiography` order with the Page-1 byline, and balances final-page biography columns via `\vfill\newpage` within the 13-page ceiling.
   - **Stage 9 — Preprint Disclosure & Concise Cover Letter**: Generates a ~190-word IEEE Cover Letter with neutral one-line `arXiv` disclosure.
   - **Stage 10 — Submission Archive Hygiene & PDF eXpress Simulation**: Packages strictly referenced LaTeX sources + `.bbl` and verifies standalone two-pass `pdflatex` compilation without `bibtex`.

2. **Executable QA & Packaging Scripts** (`scripts/`)
   - `scripts/audit_ieee_latex.py`: Checks hardcoded `\tag`, non-`[!t]` floats, missing post-equation blank lines (broken paragraph indents), Unicode punctuation & `\textbf{\(...\)}` math bugs, monotonic `Fig./Table/Table S` ordering, uncited `.bib` keys, byline-vs-biography order mismatches, promotional hype words, unreferenced image files, `.bbl` readiness, and `Overfull/Underfull \hbox` logs.
   - `scripts/package_submission.py`: Builds clean upload archives (`<Prefix>_LaTeX_Source.zip` and `<Prefix>_Figures_600dpi.zip` renamed `Fig1..FigN` in appearance order) and runs an isolated temp-directory two-pass `pdflatex` dry-run simulating **IEEE PDF eXpress / ScholarOne**.

---

## Installation

### Google Antigravity
- **Workspace-level** (single project):
  ```bash
  git clone https://github.com/JayChou86/ieee-transactions-revision.git .agents/skills/ieee-transactions-revision
  ```
- **Global** (all projects on your machine):
  ```bash
  git clone https://github.com/JayChou86/ieee-transactions-revision.git ~/.gemini/config/skills/ieee-transactions-revision
  ```

### Claude Code / Codex
```bash
git clone https://github.com/JayChou86/ieee-transactions-revision.git ~/.claude/skills/ieee-transactions-revision
```

---

## Standalone CLI Usage

```bash
# 1. Run full structural, numbering, prose & log audit (optional: pip install pymupdf for PDF page-float map)
python scripts/audit_ieee_latex.py path/to/main.tex --supplement path/to/supplement.tex

# 2. Build clean upload zips & run isolated 2-pass pdflatex (PDF eXpress dry-run)
python scripts/package_submission.py path/to/submission_package_root --prefix TWC
```

---

## 中文简介

本项目提炼自通信与信号处理方向 **IEEE Transactions（TWC / JSAC / TSP / TVT）** 论文从长初稿/预印本到 13 页双栏期刊终稿的完整重构与精修实战经验，封装为通用 **AI 编程智能体 Skill**，包含：
- **十阶段重构与润色方法论**（`SKILL.md` 及 `references/revision-methodology-and-case-study.md`）：覆盖 9–10 节碎片化初稿向黄金 6 节收敛、评价指标后移、3–4 维高密度 `booktabs` 大表重构、原始数据与统计口径消歧、动词驱动与三步实验段学术英语范式、中式直译通信术语修正、无顶栏 600 DPI 双栏原生图件规范、`[!t]` 浮动体与公式后缩进微排版、作者简介双栏对称收尾及 ~190 词精炼投稿信（含 `arXiv` 合规单句披露）。
- **双自动化质检与打包工具**（`scripts/audit_ieee_latex.py` 与 `scripts/package_submission.py`）：一键排查编号乱序、排版隐患、冗余未引用图片及文献缺漏，并在独立空目录执行两遍免 `bibtex` 的 `pdflatex` 编译验证，确保上传 **IEEE PDF eXpress / ScholarOne** 一次通过。

---

## Citation & Origin

Distilled from the revision workflow of:
> W. Bi, P. Chen, X. Hu, and W. Wang, "Residual-Closed-Loop SAGE–Brent Estimation for Unknown-Order Wideband Underwater Acoustic Channels," *arXiv preprint arXiv:2611.13699*, 2026. https://arxiv.org/abs/2611.13699

## License

MIT License. See [LICENSE](./LICENSE).
