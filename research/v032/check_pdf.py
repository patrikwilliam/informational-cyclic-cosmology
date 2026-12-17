"""Extract, validate and render the v0.3.2 PDF; visual judgment remains manual."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess

import pdfplumber
from PIL import Image, ImageDraw
from pypdf import PdfReader


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def main():
    root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", type=Path,
                        default=root / "output/pdf/Informational-Cyclic-Cosmology-v0.3.2.pdf")
    args = parser.parse_args()
    pdf = args.pdf.resolve()
    build_path = root / "output/pdf/Informational-Cyclic-Cosmology-v0.3.2.build.json"
    build = json.loads(build_path.read_text())
    require(build["source_sha256"] == hashlib.sha256((root / "PAPER.md").read_bytes()).hexdigest(),
            "PDF build source is stale")
    require(build["pdf_sha256"] == hashlib.sha256(pdf.read_bytes()).hexdigest(),
            "PDF differs from its build record")
    out = root / "tmp/pdfs/v032/qa"
    out.mkdir(parents=True, exist_ok=True)
    reader = PdfReader(pdf)
    texts = [p.extract_text() for p in reader.pages]
    for expected in ("VERSION 0.3.2", "11 November 2026", "Patrik William Pustejovsky",
                     "0009-0008-1618-6619", "10.5281/zenodo.21115416"):
        require(expected in texts[0], f"Title-page metadata missing: {expected}")
    require(all("v0.3.2" in t for t in texts), "Running header mismatch")
    joined = "\n".join(texts)
    require("MATHPLACEHOLDER" not in joined and "\ufffd" not in joined,
            "Unresolved placeholder or replacement character")
    (out / "pages.txt").write_text("\n\n".join(
        f"=== PDF PAGE {i} ===\n{text}" for i, text in enumerate(texts, 1)))
    links = [str(a.get_object()["/A"]["/URI"]) for p in reader.pages
             for a in p.get("/Annots", []) if a.get_object().get("/A", {}).get("/URI")]
    require(all(link.startswith("https://") for link in links), "Non-HTTPS PDF link")
    for identifier in ("2108.13369v3", "1505.03707v2", "1810.06512v2",
                       "2411.13605v2", "1310.0738v2"):
        require(f"https://arxiv.org/abs/{identifier}" in links, f"Missing citation: {identifier}")
    require(any("research/v031/lean/README.md" in link for link in links), "Missing historical Lean link")
    require(any("research/v032/lean/README.md" in link for link in links), "Missing current Lean scope link")
    require("https://doi.org/10.1007/s00023-022-01215-8" in links, "Missing kernel reference")
    require(any("research/v031/access/README.md" in link for link in links), "Missing historical access link")
    require(any("research/v032/README.md" in link for link in links), "Missing new supplement link")
    for identifier in ("1611.00375v2", "1411.2963v2"):
        require(f"https://arxiv.org/abs/{identifier}" in links, f"Missing new citation: {identifier}")
    start = next(i for i, t in enumerate(texts, 1) if "Appendix F." in t and "F.1 Scope" in t)
    access_start = next(i for i, t in enumerate(texts, 1)
                        if "Appendix G." in t and "G.1 What timing-label" in t)
    capture_start = next(i for i, t in enumerate(texts, 1)
                         if "Appendix H." in t and "H.1 Two obstructions" in t)
    end = next(i for i, t in enumerate(texts, 1) if i >= start and "References" in t)
    appendix = " ".join(re.sub(r"(?<=\w)-\n(?=\w)", "", "\n".join(texts[start-1:end])).split())
    for term in ("F.1 Scope", "F.2 One fixed Hamiltonian", "F.3 Analytic finite-window",
                 "F.4 Disturbance", "F.5 Fixed point", "F.6 Prior art",
                 "not be described as an end-to-end", "second write", "not inherited",
                 "Miyadera", "Jacob", "terminal"):
        require(term in appendix, f"Missing appendix content: {term}")
    access = " ".join(re.sub(r"(?<=\w)-\n(?=\w)", "", "\n".join(texts[access_start-1:end])).split())
    for term in ("G.1 What timing-label", "G.2 Locality", "G.3 Physical",
                 "no Lean coverage", "not confidence intervals", "Erlang",
                 "not a theorem about every", "not an aeonic transition"):
        require(term in access, f"Missing access boundary: {term}")
    capture = " ".join(re.sub(r"(?<=\w)-\n(?=\w)", "", "\n".join(texts[capture_start-1:end])).split())
    for term in ("H.1 Two obstructions", "H.2 Whole upstream", "H.3 Effective capture",
                 "H.4 Analytic finite-time", "H.5 Verification", "does not formalize",
                 "not an autonomously generated", "theorem against every physical bath",
                 "not the common bus", "not a selected", "not permanent"):
        require(term in capture, f"Missing capture boundary: {term}")

    outliers, anomalies = [], []
    with pdfplumber.open(pdf) as doc:
        for number, page in enumerate(doc.pages, 1):
            for char in page.chars:
                if not char.get("text", "").strip():
                    continue
                if (char["x0"] < 35 or char["x1"] > page.width - 35 or
                        char["top"] < 5 or char["bottom"] > page.height - 5):
                    item = {"page": number, "text": char["text"], "font": char["fontname"]}
                    known = (("MathJax_Size1" in char["fontname"] and char["text"] in {"∥", "∣"}
                              and char["height"] > page.height) or
                             ("MathJax_Size4" in char["fontname"] and char["text"] in {"⎜", "⎟"}
                              and char["height"] > page.height) or
                             ("MathJax_Main-Regular" in char["fontname"] and char["text"] == "–"
                              and char["x1"] - char["x0"] > page.width))
                    (anomalies if known else outliers).append(item)
    bundled = Path.home() / ".cache/codex-runtimes/codex-primary-runtime/dependencies/bin/override/pdftoppm"
    poppler = os.environ.get("PDFTOPPM") or shutil.which("pdftoppm") or str(bundled)
    for pattern in ("page-*.png", "detail-*.png", "contact-*.png"):
        for old_render in out.glob(pattern):
            old_render.unlink()
    subprocess.run([poppler, "-r", "65", "-png", str(pdf), str(out / "page")], check=True, timeout=180)
    pages = sorted(out.glob("page-*.png"))
    require(len(pages) == len(reader.pages), "Rendered page count mismatch")
    for first in range(0, len(pages), 12):
        sheet = Image.new("RGB", (1080, 2136), "#d8d8d8")
        draw = ImageDraw.Draw(sheet)
        for i, file in enumerate(pages[first:first + 12]):
            with Image.open(file) as source:
                im = source.convert("RGB")
            im.thumbnail((346, 498))
            x, y = i % 3 * 360 + 7, i // 3 * 534 + 25
            sheet.paste(im, (x, y))
            draw.text((x, y - 19), f"Page {first + i + 1}", fill="black")
        sheet.save(out / f"contact-{first // 12 + 1}.png")
    details = {1, 2, 3, len(pages), *range(start, min(end + 2, len(pages)) + 1),
               *[x["page"] for x in anomalies + outliers]}
    for number in sorted(details):
        subprocess.run([poppler, "-f", str(number), "-l", str(number), "-r", "120",
                        "-singlefile", "-png", str(pdf), str(out / f"detail-{number:02d}")],
                       check=True, timeout=30)
    report = {"pdf": str(pdf), "pdf_sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(),
              "source_sha256": hashlib.sha256((root / "PAPER.md").read_bytes()).hexdigest(),
              "pages": len(pages), "https_links": len(links), "appendix_pages": [start, end],
              "access_appendix_pages": [access_start, end],
              "capture_appendix_pages": [capture_start, end],
              "margin_outliers": outliers, "font_bbox_anomalies": anomalies,
              "visual_inspection": "pending manual inspection"}
    (out / "qa.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    require(not outliers, "Review unexplained PDF margin outliers")


if __name__ == "__main__":
    main()
