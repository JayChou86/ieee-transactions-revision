#!/usr/bin/env python3
"""Automated quality & compliance audit for IEEE Transactions LaTeX manuscripts.

Checks:
1. Hardcoded \\tag{...} equations (should use auto-numbering).
2. Non-top float specifiers (all figure/table environments should use [!t]).
3. Missing blank lines after period-ended equations before capitalized new sentences.
4. Unicode punctuation traps (em-dash, curly quotes/apostrophes) & \\textbf{\\(} math-bolding bugs.
5. Monotonic first-mention ordering of Fig. 1..N, Table I..M, and Supplementary Table S1..SK.
6. Bibliography hygiene: uncited .bib keys vs. cited keys.
7. Author order consistency between \\author{...} and \\begin{IEEEbiography}.
8. LaTeX log & PDF health (page count, float map, Overfull/Underfull hbox, float-only warnings).
"""
import argparse
import pathlib
import re
import sys


ROMAN_TO_INT = {
    'I': 1, 'II': 2, 'III': 3, 'IV': 4, 'V': 5,
    'VI': 6, 'VII': 7, 'VIII': 8, 'IX': 9, 'X': 10,
    'XI': 11, 'XII': 12,
}


def strip_comments(tex: str) -> str:
    return re.sub(r'(?<!\\)%.*', '', tex)


def extract_labels_in_envs(tex: str, env_pattern: str) -> list[str]:
    labels = []
    for m in re.finditer(
        rf'\\begin\{{({env_pattern})\}}.*?\\end\{{\1\}}', tex, flags=re.DOTALL
    ):
        block = m.group(0)
        for lm in re.finditer(r'\\label\{([^}]+)\}', block):
            labels.append(lm.group(1))
    return labels


def check_monotonic_mentions(tex: str, labels: list[str], kind: str) -> list[str]:
    issues = []
    label_to_num = {lab: idx + 1 for idx, lab in enumerate(labels)}
    first_pos = {}
    for lab, num in label_to_num.items():
        m = re.search(rf'\\ref\{{{re.escape(lab)}\}}', tex)
        if not m:
            issues.append(f'{kind} #{num} (\\label{{{lab}}}) is never \\ref-cited in main text.')
        else:
            first_pos[num] = m.start()
    ordered_by_pos = [num for num, _ in sorted(first_pos.items(), key=lambda kv: kv[1])]
    if ordered_by_pos != sorted(ordered_by_pos):
        issues.append(
            f'{kind} first-mention order is out of sequence: {ordered_by_pos} (expected {sorted(ordered_by_pos)}).'
        )
    return issues


def audit(main_tex_path: pathlib.Path, supp_tex_path: pathlib.Path | None = None) -> int:
    raw = main_tex_path.read_text(encoding='utf-8')
    clean = strip_comments(raw)
    lines = raw.splitlines()
    issues: list[str] = []

    # 1. Hardcoded \tag{
    for idx, line in enumerate(lines, 1):
        if r'\tag{' in strip_comments(line):
            issues.append(f'L{idx}: Hardcoded \\tag{{...}} found (use auto-numbered equations).')

    # 2. Float specifiers must be [!t]
    for idx, line in enumerate(lines, 1):
        s = strip_comments(line)
        m = re.search(r'\\begin\{(figure\*?|table\*?)\}(\[[^\]]*\])?', s)
        if m and m.group(2) != '[!t]':
            issues.append(f'L{idx}: {m.group(1)} uses "{m.group(2) or ""}" instead of "[!t]".')

    # 3. Period-ended equations followed immediately by a capitalized sentence without blank line
    for idx in range(len(lines) - 1):
        if r'\end{equation}' in strip_comments(lines[idx]):
            prev_eq = '\n'.join(lines[max(0, idx - 5):idx + 1])
            nxt = strip_comments(lines[idx + 1]).strip()
            if re.search(r'\.\s*\}?\s*\\end\{equation\}', prev_eq) and nxt:
                if re.match(r'^(?:[A-Z]|\\[a-zA-Z]+\{[A-Z])', nxt) and not nxt.startswith(r'\end{'):
                    issues.append(
                        f'L{idx+1}: Period-ended equation followed directly by "{nxt[:35]}..." without blank line (suppresses paragraph indent).'
                    )

    # 4. Unicode punctuation & \textbf{\(
    bad_chars = {'\u2014': 'em-dash (use ---)', '\u2019': "curly apostrophe (use ')", '\u201c': 'left curly quote (use ``)', '\u201d': "right curly quote (use '')"}
    for idx, line in enumerate(lines, 1):
        s = strip_comments(line)
        for ch, desc in bad_chars.items():
            if ch in s:
                issues.append(f'L{idx}: Unicode {desc}.')
        if re.search(r'\\textbf\{\\\(', s):
            issues.append(f'L{idx}: \\textbf{{\\(...\\)}} does not embolden math; use \\mathbf{{...}}.')

    # 5. Monotonic ordering of Figures, Tables, and Supplementary Tables
    fig_labels = extract_labels_in_envs(clean, r'figure\*?')
    tab_labels = []
    for m in re.finditer(r'\\begin\{(table\*?)\}.*?\\end\{\1\}', clean, flags=re.DOTALL):
        # Only top-level table caption label (first \label in table)
        lm = re.search(r'\\caption\{.*?\}\s*\\label\{([^}]+)\}', m.group(0), flags=re.DOTALL)
        if lm:
            tab_labels.append(lm.group(1))
    issues.extend(check_monotonic_mentions(clean, fig_labels, 'Figure'))
    issues.extend(check_monotonic_mentions(clean, tab_labels, 'Table'))

    supp_mentions = []
    for m in re.finditer(r'Table(?:s)?~S(\d+)(?:--S(\d+))?', clean):
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else a
        for k in range(a, b + 1):
            if k not in supp_mentions:
                supp_mentions.append(k)
    if supp_mentions and supp_mentions != list(range(1, max(supp_mentions) + 1)):
        issues.append(f'Supplementary Table first-mention sequence is {supp_mentions} (expected 1..{max(supp_mentions)}).')

    if supp_tex_path and supp_tex_path.exists():
        supp_clean = strip_comments(supp_tex_path.read_text(encoding='utf-8'))
        supp_defs = [int(x) for x in re.findall(r'Table\s+S(\d+)\.', supp_clean)]
        if supp_mentions and set(supp_mentions) != set(supp_defs):
            issues.append(f'Supplement defines Tables S{supp_defs}, but main text cites S{sorted(set(supp_mentions))}.')

    # 6. Bibliography check
    bib_match = re.search(r'\\bibliography\{([^}]+)\}', clean)
    if bib_match:
        bib_path = main_tex_path.parent / f'{bib_match.group(1)}.bib'
        if bib_path.exists():
            bib_text = bib_path.read_text(encoding='utf-8')
            bib_keys = set(re.findall(r'@\w+\{\s*([^,\s]+)\s*,', bib_text))
            cited_keys = set()
            for cm in re.finditer(r'\\cite\{([^}]+)\}', clean):
                for k in cm.group(1).split(','):
                    cited_keys.add(k.strip())
            uncited = sorted(bib_keys - cited_keys)
            missing = sorted(cited_keys - bib_keys)
            if uncited:
                issues.append(f'Uncited .bib entries ({len(uncited)}): {uncited}')
            if missing:
                issues.append(f'Missing .bib entries ({len(missing)}): {missing}')

    # 7. Author byline vs. IEEEbiography order
    auth_m = re.search(r'\\author\{([^\\]+)', clean)
    bio_names = re.findall(r'\\begin\{IEEEbiography\}(?:\s*\[(?:\{.*?\}|[^\]]*)\])?\s*\{([^}]+)\}', clean, flags=re.DOTALL)
    if auth_m and bio_names:
        byline_raw = auth_m.group(1).replace('~', ' ').replace(' and ', ',')
        byline_names = [n.strip() for n in byline_raw.split(',') if n.strip()]
        if byline_names != bio_names:
            issues.append(f'Biography order {bio_names} != author byline order {byline_names}.')

    # 8. Academic prose hype-word & mechanical-connector advisory check
    prose_body = re.sub(r'\\begin\{IEEEbiography\}.*?\\end\{IEEEbiography\}', '', clean, flags=re.DOTALL)
    hype_pat = re.compile(r'\b(novel|remarkable|remarkably|dramatic|dramatically|revolutionary|first\s+ever|unprecedented)\b', re.IGNORECASE)
    advisories: list[str] = []
    for idx, line in enumerate(lines, 1):
        s = strip_comments(line)
        if r'\title{' in s or r'\bibitem' in s:
            continue
        hm = hype_pat.search(s)
        if hm:
            advisories.append(f'L{idx}: Promotional word "{hm.group(0)}" (prefer concrete mechanism verb/metric).')
        if re.match(r'^\s*(Moreover|Furthermore),\s', s):
            advisories.append(f'L{idx}: Mechanical connector "{s.strip()[:15]}..." (prefer causal transition).')

    # 9. Image existence, unreferenced assets & .bbl readiness (PDF eXpress)
    inc_imgs = set(re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}', clean))
    for rel_img in sorted(inc_imgs):
        if not (main_tex_path.parent / rel_img).exists():
            issues.append(f'Missing referenced image: {rel_img}')
    for sub_dir in ('figures', 'fig2'):
        d = main_tex_path.parent / sub_dir
        if d.exists():
            for f in sorted(d.iterdir()):
                if f.is_file():
                    rel = f'{sub_dir}/{f.name}'
                    if rel not in inc_imgs:
                        advisories.append(f'Unreferenced asset in source folder: {rel} (exclude from upload zip).')
    bbl_path = main_tex_path.with_suffix('.bbl')
    if not bbl_path.exists():
        issues.append('Missing main.bbl (required by IEEE PDF eXpress / ScholarOne when BibTeX is not run).')

    # 10. Log & PDF diagnostics
    for tag, lp in [('Main', main_tex_path.with_suffix('.log'))] + ([('Supplement', supp_tex_path.with_suffix('.log'))] if supp_tex_path else []):
        if lp.exists():
            log_text = lp.read_text(encoding='utf-8', errors='replace')
            for l in log_text.splitlines():
                if any(k in l for k in ('Overfull \\hbox', 'Underfull \\hbox', 'float specifier changed', 'Undefined control sequence', 'LaTeX Warning: Reference')):
                    issues.append(f'{tag} log: {l.strip()}')

    pdf_path = main_tex_path.with_suffix('.pdf')
    if pdf_path.exists():
        try:
            import fitz
            doc = fitz.open(str(pdf_path))
            print(f'[PDF] {pdf_path.name}: {len(doc)} pages')
            for i, page in enumerate(doc):
                txt = page.get_text()
                flts = re.findall(r'(?:Fig\.\s*\d+\.|TABLE\s+[IVX]+|Algorithm\s+\d+)', txt)
                if flts:
                    print(f'  Page {i+1:2d}: {flts}')
        except Exception as exc:
            print(f'[PDF] Could not inspect via PyMuPDF: {exc}')

    print(f'[Summary] Figures={len(fig_labels)}, Tables={len(tab_labels)}, SuppTables={len(supp_mentions)}, Biographies={len(bio_names)}')
    if advisories:
        print(f'[STYLE ADVISORY] {len(advisories)} prose suggestion(s):')
        for adv in advisories[:15]:
            print(f'  * {adv}')
    if issues:
        print(f'[FAIL] {len(issues)} issue(s) detected:')
        for item in issues:
            print(f'  - {item}')
        return 1
    print('[PASS] Zero structural, numbering, typography, or bibliography issues detected.')
    return 0


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Audit IEEE Transactions LaTeX manuscript.')
    parser.add_argument('main_tex', type=pathlib.Path, help='Path to main.tex')
    parser.add_argument('--supplement', type=pathlib.Path, default=None, help='Optional path to supplement.tex')
    args = parser.parse_args()
    sys.exit(audit(args.main_tex, args.supplement))
