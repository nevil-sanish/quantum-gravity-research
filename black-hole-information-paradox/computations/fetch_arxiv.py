#!/usr/bin/env python3
"""Fetch an arXiv paper into papers/<slug>/: PDF, LaTeX source, and a .md copy.

Usage: python -I fetch_arxiv.py <arxiv_id> <slug> [<expected title words>]
The arXiv API title is printed so the caller can verify the ID matches the intended paper.
"""
import gzip, io, re, sys, tarfile, time, urllib.request, xml.etree.ElementTree as ET
from pathlib import Path

PAPERS = Path(__file__).resolve().parent.parent / "papers"
UA = {"User-Agent": "research-fetch/0.1"}
NS = {"a": "http://www.w3.org/2005/Atom"}


def get(url):
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return r.read()
        except Exception as e:
            if attempt == 2:
                raise
            time.sleep(5)


def meta(aid):
    xml = get(f"https://export.arxiv.org/api/query?id_list={aid}")
    e = ET.fromstring(xml).find("a:entry", NS)
    if e is None or e.find("a:title", NS) is None:
        raise SystemExit(f"NOT FOUND: {aid}")
    t = lambda k: " ".join(e.find(k, NS).text.split())
    return {
        "title": t("a:title"),
        "abstract": t("a:summary"),
        "published": e.find("a:published", NS).text[:10],
        "authors": ", ".join(a.find("a:name", NS).text for a in e.findall("a:author", NS)),
    }


def tex_from_source(blob):
    try:
        tf = tarfile.open(fileobj=io.BytesIO(blob), mode="r:*")
        texs = [(m.name, tf.extractfile(m).read()) for m in tf.getmembers()
                if m.isfile() and m.name.endswith(".tex")]
        texs.sort(key=lambda x: (b"\\documentclass" not in x[1], x[0]))
        return "\n\n".join(f"%%%% FILE: {n}\n" + b.decode("utf-8", "replace") for n, b in texs)
    except tarfile.ReadError:
        try:
            raw = gzip.decompress(blob)
        except OSError:
            raw = blob
        s = raw.decode("utf-8", "replace")
        return s if "\\begin" in s or "\\section" in s else ""


def main():
    aid, slug = sys.argv[1], sys.argv[2]
    d = PAPERS / slug
    d.mkdir(parents=True, exist_ok=True)
    m = meta(aid)
    print(f"{aid} | {m['published']} | {m['title']} | {m['authors'][:80]}")
    pdf = d / f"{slug}.pdf"
    if not pdf.exists():
        pdf.write_bytes(get(f"https://arxiv.org/pdf/{aid}"))
    src = get(f"https://arxiv.org/e-print/{aid}")
    (d / f"{slug}-source.bin").write_bytes(src)
    tex = tex_from_source(src)
    body, note = tex, "Body: concatenated arXiv LaTeX source (exact equations)."
    if not tex:
        import subprocess
        body = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True).stdout
        note = "Body: pdftotext of the PDF. WARNING: may be garbled (equations especially)."
    md = (f"# {m['title']}\n\n- **Authors:** {m['authors']}\n"
          f"- **arXiv:** [{aid}](https://arxiv.org/abs/{aid}) (first posted {m['published']})\n"
          f"- **Local PDF:** [{slug}.pdf]({slug}.pdf)\n- {note}\n\n## Abstract\n\n{m['abstract']}\n\n"
          f"## Full text\n\n```latex\n{body}\n```\n")
    (d / f"{slug}.md").write_text(md)
    time.sleep(3)


if __name__ == "__main__":
    main()
