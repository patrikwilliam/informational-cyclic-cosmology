"""Check v0.3.0 metadata, retained proof records and historical change boundaries."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import zipfile

try:
    import yaml
except ModuleNotFoundError:
    yaml = None


ROOT = Path(__file__).resolve().parents[2]


def require(value, message):
    if not value:
        raise RuntimeError(message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_citation(path):
    if yaml is not None:
        return yaml.safe_load(path.read_text())
    # macOS supplies Ruby's YAML parser; do not hand-parse structured metadata.
    parsed = subprocess.run(
        ["ruby", "-rjson", "-ryaml", "-e",
         "puts JSON.generate(YAML.safe_load(File.read(ARGV[0])))", str(path)],
        text=True, capture_output=True, check=True, timeout=30)
    return json.loads(parsed.stdout)


def section(text, start, end):
    return text.split(start, 1)[1].split(end, 1)[0]


def check_record(directory, name):
    record = json.loads((directory / name).read_text())
    require(record["status"] == "passed", f"Failed record: {name}")
    for filename, expected in record["source_sha256"].items():
        require(digest(directory / filename) == expected, f"Stale proof/source record: {filename}")
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous-archive", type=Path,
                        default=ROOT.parent / "Informational-Cyclic-Cosmology-v0.2.0.zip")
    parser.add_argument("--archive", type=Path)
    args = parser.parse_args()
    paper = (ROOT / "PAPER.md").read_text()
    citation = read_citation(ROOT / "CITATION.cff")
    require(citation["version"] == citation["preferred-citation"]["version"] == "0.3.0", "Version mismatch")
    require(str(citation["date-released"]) == "2026-11-03", "Release date mismatch")
    require(citation["license"] == "CC-BY-4.0", "License changed")
    require(citation["doi"] == "10.5281/zenodo.21115416", "Concept DOI changed")
    require(citation["authors"][0]["orcid"] == "https://orcid.org/0009-0008-1618-6619", "ORCID changed")
    require("Version: 0.3.0\n" in paper and "Release date: 3 November 2026\n" in paper, "Paper metadata mismatch")
    pdf = ROOT / "Informational-Cyclic-Cosmology-v0.3.0.pdf"
    require(pdf.read_bytes() == (ROOT / "output/pdf" / pdf.name).read_bytes(), "Root and rendered PDF differ")
    qa = json.loads((ROOT / "tmp/pdfs/v030/qa/qa.json").read_text())
    require(qa["pdf_sha256"] == digest(pdf) and qa["source_sha256"] == digest(ROOT / "PAPER.md"), "Stale PDF QA")
    require(not qa["margin_outliers"], "Unexplained margin outliers")
    numeric = check_record(ROOT / "research/v030", "release-check-record.json")
    lean = check_record(ROOT / "research/v030/lean", "release-verification-record.json")
    require(len(lean["axioms"]) == 28, "Unexpected theorem inventory")
    require(len(numeric["suites"]) == 4, "Missing numerical suite")
    with zipfile.ZipFile(args.previous_archive) as previous:
        old = previous.read("PAPER.md").decode()
    require(section(old, "## 1. Core Postulates", "## 8. Working Summary") ==
            section(paper, "## 1. Core Postulates", "## 8. Working Summary"), "Sections 1-7 changed")
    require(section(old, "## Appendix A.", "## References") ==
            section(paper, "## Appendix A.", "## Appendix E."), "Historical appendices changed")
    require(digest(ROOT / "Informational-Cyclic-Cosmology-v0.2.0.pdf") ==
            "abfde3a47757ed01c4cad8df46e119b68627c209f0dacdd2df4033f27d1de453", "Old PDF changed")
    require(digest(args.previous_archive) ==
            "7d709a4b271eb6c1e3862356c93337d57c313b113a00d0fe46a2acbb846f9c7f", "Old archive changed")
    for name in ("mathematical", "physics"):
        report = (ROOT / f"feedback/v0.3.0-pdf-{name}-review.md").read_text()
        require(digest(pdf) in report, f"Review must identify current PDF: {name}")
    result = {"status": "passed", "version": "0.3.0", "pdf_sha256": digest(pdf),
              "source_sha256": digest(ROOT / "PAPER.md"), "pages": qa["pages"],
              "core_sections_and_old_appendices_unchanged": True,
              "numerical_suites": len(numeric["suites"]), "lean_declarations": len(lean["axioms"]),
              "scope": "Metadata/source/hash checks; review and visual conclusions are in the integration report."}
    if args.archive:
        with zipfile.ZipFile(args.archive) as archive:
            require(archive.testzip() is None, "ZIP CRC failure")
            manifest = json.loads(archive.read("ARCHIVE_MANIFEST.json"))
            require(set(archive.namelist()) == set(manifest["files"]) | {"ARCHIVE_MANIFEST.json"}, "Archive membership mismatch")
            for name, info in manifest["files"].items():
                data = archive.read(name)
                require(hashlib.sha256(data).hexdigest() == info["sha256"], f"ZIP hash mismatch: {name}")
                require(data == (ROOT / name).read_bytes(), f"Stale archive entry: {name}")
                require(not set(Path(name).parts).intersection({".lake", "tmp", "output", "__MACOSX", ".DS_Store", ".git", "verification-output"})
                        and not any(p.startswith("._") for p in Path(name).parts), f"Excluded member: {name}")
            result.update(archive_files=len(archive.namelist()), archive_sha256=digest(args.archive))
    out = ROOT / "research/v030/verification-output"
    out.mkdir(exist_ok=True)
    (out / "release-validation.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
