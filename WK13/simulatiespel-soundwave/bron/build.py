#!/usr/bin/env python3
"""Bouwt de site Simulatiespel veranderrollen (SoundWave) en maakt de pdf's met headless Chrome.

Gebruik (vanuit deze map): python3 build.py [--geen-pdf]
Studentdeel voor GitHub Pages: python3 build.py --student MAP (pagina's en pdf's van studenten, zonder docentlinks)
Teksten staan in data.py (kaarten, verloop) en in p_*.py (paginas). Bewerk die, niet de html.
"""
import pathlib, shutil, subprocess, sys, tempfile
from urllib.parse import quote

import shell
import p_index, p_docent, p_student, p_werkblad, p_kaarten, p_bord
from data import SETS

ROOT = pathlib.Path(__file__).resolve().parent.parent  # WK13/simulatiespel-soundwave
PDF = ROOT / "pdf"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PROFIEL = pathlib.Path(tempfile.mkdtemp(prefix="soundwave-chrome-"))  # schoon profiel: lege werkbladen

PAGINAS = {
    "index.html": p_index.pagina,
    "docent.html": p_docent.pagina,
    "student.html": p_student.pagina,
    "werkblad.html": p_werkblad.pagina,
    "kaarten.html": p_kaarten.pagina,
    "bord.html": p_bord.pagina,
    "poster.html": p_werkblad.poster,
}

PDFS = [
    ("docent.html", "Docentinstructie_SoundWave.pdf"),
    ("student.html", "Spelinstructie_SoundWave_studenten.pdf"),
    ("werkblad.html", "Werkblad_SoundWave.pdf"),
    ("poster.html", "Poster_houding-invloed_A3.pdf"),
] + [(f"kaarten.html?set={n}", f"Spelkaarten_SoundWave_set-{n}.pdf") for n, *_ in SETS]

STUDENT = ["student.html", "werkblad.html", "poster.html"]  # wat studenten mogen zien (zie de callout op index.html)


def student(uit):
    """Schrijft het studentdeel naar map uit; de pdf's komen uit een eerdere volledige build."""
    shell.NAV = shell.NAV_STUDENT
    (uit / "pdf").mkdir(parents=True, exist_ok=True)
    for naam in STUDENT:
        (uit / naam).write_text(PAGINAS[naam](), encoding="utf-8")
        print("html", naam)
    for bron, pdf in PDFS:
        if bron in STUDENT:
            shutil.copy2(PDF / pdf, uit / "pdf" / pdf)
            print("pdf ", pdf)


def main():
    if "--student" in sys.argv:
        return student(pathlib.Path(sys.argv[sys.argv.index("--student") + 1]).resolve())
    ROOT.mkdir(parents=True, exist_ok=True)
    PDF.mkdir(exist_ok=True)
    for naam, maak in PAGINAS.items():
        (ROOT / naam).write_text(maak(), encoding="utf-8")
        print("html", naam)
    if "--geen-pdf" in sys.argv:
        return
    for bron, uit in PDFS:
        pad, _, query = bron.partition("?")
        url = "file://" + quote(str(ROOT / pad)) + (("?" + query) if query else "")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check",
                        f"--user-data-dir={PROFIEL}", "--no-pdf-header-footer", "--virtual-time-budget=3000",
                        f"--print-to-pdf={PDF / uit}", url],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
        print("pdf ", uit)


if __name__ == "__main__":
    main()
