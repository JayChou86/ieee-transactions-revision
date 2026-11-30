#!/usr/bin/env python3
"""Build clean IEEE Transactions upload archives and verify via isolated PDF eXpress dry-run.

1. Extracts strictly referenced images from main.tex (excluding unreferenced photos/drafts).
2. Packages TWC_LaTeX_Source.zip (main.tex, main.bbl, .bib, .cls, .bst, referenced images only).
3. Packages TWC_Figures_600dpi.zip (body figures renamed Fig1..FigN in exact appearance order).
4. Unzips TWC_LaTeX_Source.zip into an isolated temporary folder and runs two passes of pdflatex
   WITHOUT bibtex to prove out-of-the-box IEEE PDF eXpress / ScholarOne compilability.
"""
import argparse
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile


def strip_comments(tex: str) -> str:
    return re.sub(r'(?<!\\)%.*', '', tex)


def build_archives(pkg_root: pathlib.Path, pdflatex: str, prefix: str = 'TWC') -> int:
    src_dir = pkg_root / '03_LaTeX_Source'
    out_dir = pkg_root / '04_Archives_For_Upload'
    out_dir.mkdir(parents=True, exist_ok=True)

    main_tex = src_dir / 'main.tex'
    clean = strip_comments(main_tex.read_text(encoding='utf-8'))

    # Body figures in exact appearance order (inside figure / figure* environments)
    body_figs: list[str] = []
    for m in re.finditer(r'\\begin\{figure\*?\}.*?\\end\{figure\*?\}', clean, flags=re.DOTALL):
        for im in re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}', m.group(0)):
            if im not in body_figs:
                body_figs.append(im)

    # All referenced images (including IEEEbiography photos)
    all_imgs: list[str] = []
    for im in re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}', clean):
        if im not in all_imgs:
            all_imgs.append(im)

    bib_m = re.search(r'\\bibliography\{([^}]+)\}', clean)
    bib_file = f'{bib_m.group(1)}.bib' if bib_m else 'references_verified.bib'

    core_files = ['main.tex', 'main.bbl', bib_file, 'IEEEtran.cls', 'IEEEtran.bst']
    src_zip = out_dir / f'{prefix}_LaTeX_Source.zip'
    with zipfile.ZipFile(src_zip, 'w', compression=zipfile.ZIP_DEFLATED) as zf:
        for cf in core_files:
            p = src_dir / cf
            if not p.exists():
                print(f'[ERROR] Required source file missing: {p}')
                return 1
            zf.write(p, arcname=cf)
        for rel_im in all_imgs:
            p = src_dir / rel_im
            if not p.exists():
                print(f'[ERROR] Referenced image missing: {p}')
                return 1
            zf.write(p, arcname=rel_im)

    fig_zip = out_dir / f'{prefix}_Figures_600dpi.zip'
    with zipfile.ZipFile(fig_zip, 'w', compression=zipfile.ZIP_DEFLATED) as zf:
        for idx, rel_im in enumerate(body_figs, 1):
            p = src_dir / rel_im
            ext = p.suffix
            zf.write(p, arcname=f'Fig{idx}{ext}')
            print(f'  Mapped Fig{idx}{ext} <- {rel_im}')

    # Isolated 2-pass pdflatex verification (no bibtex, simulating IEEE PDF eXpress)
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = pathlib.Path(tmp)
        with zipfile.ZipFile(src_zip, 'r') as zf:
            zf.extractall(tmp_path)
        for run in (1, 2):
            res = subprocess.run(
                [pdflatex, '-interaction=nonstopmode', '-halt-on-error', 'main.tex'],
                cwd=tmp_path, capture_output=True, text=True, encoding='utf-8', errors='replace'
            )
            if res.returncode != 0:
                print(f'[FAIL] Isolated PDF eXpress dry-run failed on pass {run}:')
                print('\n'.join(res.stdout.splitlines()[-30:]))
                return 1
        built_pdf = tmp_path / 'main.pdf'
        log_txt = (tmp_path / 'main.log').read_text(encoding='utf-8', errors='replace')
        undef = [l for l in log_txt.splitlines() if 'Undefined' in l or 'LaTeX Warning: Reference' in l or 'LaTeX Warning: Citation' in l]
        if undef:
            print('[FAIL] Undefined references/citations in isolated build:', undef)
            return 1
        print(f'[PASS] Isolated 2-pass pdflatex dry-run succeeded ({built_pdf.stat().st_size} bytes).')

    print(f'[OK] Wrote {src_zip.name} ({src_zip.stat().st_size} bytes, {len(core_files)+len(all_imgs)} files)')
    print(f'[OK] Wrote {fig_zip.name} ({fig_zip.stat().st_size} bytes, {len(body_figs)} figures)')
    return 0


if __name__ == '__main__':
    default_tex = shutil.which('pdflatex') or r'D:\texlive\2026\bin\windows\pdflatex.exe'
    ap = argparse.ArgumentParser(description='Package and dry-run IEEE Transactions LaTeX submission.')
    ap.add_argument('package_root', type=pathlib.Path, help='Root submission directory (containing 03_LaTeX_Source)')
    ap.add_argument('--pdflatex', default=default_tex, help='Path to pdflatex binary')
    ap.add_argument('--prefix', default='TWC', help='Archive filename prefix (default: TWC)')
    args = ap.parse_args()
    sys.exit(build_archives(args.package_root, args.pdflatex, args.prefix))
