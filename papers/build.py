"""Create reproducible single-file source archives and build each in isolation."""

from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo
import os
import re
import subprocess

ROOT = Path(__file__).resolve().parent
PAPERS = ("two-chains", "exceptional-gaps", "three-pass", "fixed-budget")
ENV = {
    **os.environ,
    "SOURCE_DATE_EPOCH": "1796688000",
    "FORCE_SOURCE_DATE": "1",
    "TZ": "UTC",
}


def build(name):
    src = (ROOT / name / "main.tex").read_bytes()
    with TemporaryDirectory() as tmp:
        work = Path(tmp)
        dest = work / f"{name}.zip"
        info = ZipInfo("main.tex", date_time=(2026, 12, 8, 0, 0, 0))
        info.external_attr = 0o100644 << 16
        with ZipFile(dest, "w") as z:
            z.writestr(info, src, compress_type=ZIP_DEFLATED)
        with ZipFile(dest) as z:
            if z.namelist() != ["main.tex"] or z.read("main.tex") != src:
                raise ValueError("Unexpected archive content")
            z.extractall(work)
        for _ in range(3):
            r = subprocess.run(
                [
                    "pdflatex",
                    "-no-shell-escape",
                    "-halt-on-error",
                    "-interaction=nonstopmode",
                    "main.tex",
                ],
                cwd=work,
                env=ENV,
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
            )
            if r.returncode:
                raise RuntimeError(r.stdout[-1800:])
        log = (work / "main.log").read_text(errors="replace")
        issues = re.findall(
            r"^.*(?:Warning:|Overfull|Underfull|Missing character|undefined references).*",
            log,
            re.M,
        )
        if issues:
            raise ValueError(name + "\n" + "\n".join(issues))
        aux = (work / "main.aux").read_text()
        cites = {
            s
            for entry in re.findall(r"\\citation\{([^}]+)\}", aux)
            for s in entry.split(",")
        }
        refs = set(re.findall(r"\\bibcite\{([^}]+)\}", aux))
        if not refs or cites != refs:
            raise ValueError(f"{name} citation mismatch: {cites ^ refs}")
        print(f"{name}: {len(refs)} references")
        for ext in ("pdf", "zip"):
            data = ((work / "main.pdf") if ext == "pdf" else dest).read_bytes()
            out = ROOT / name / f"{name}.{ext}"
            out.write_bytes(data)
            print(sha256(data).hexdigest(), out.relative_to(ROOT))


if __name__ == "__main__":
    for paper in PAPERS:
        build(paper)
