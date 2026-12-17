"""Check v0.3.1 metadata, evidence hashes and preserved historical boundaries."""

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import zipfile


ROOT = Path(__file__).resolve().parents[2]
PREVIOUS_PDF = "523a947fb93f22130433e8537f2071ac8137b4a54cf6c5d245765714bad97ca5"
PREVIOUS_ZIP = "723ed6652a227ed6ec1b5d4de3445d7ef896d59db60832ac0aa8f80726b1c731"
UNCHANGED_APPENDIX_F = "a040bbe9d6c0c4b6916ee5e80aef9c699ad0ebbd990687e680ef58daf2348654"


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def section(text, start, end):
    return text.split(start, 1)[1].split(end, 1)[0]


def citation():
    try:
        import yaml
    except ModuleNotFoundError:
        result = subprocess.run(
            ["ruby", "-rjson", "-ryaml", "-e",
             "puts JSON.generate(YAML.safe_load(File.read(ARGV[0])))", str(ROOT / "CITATION.cff")],
            capture_output=True, text=True, check=True, timeout=30)
        return json.loads(result.stdout)
    return yaml.safe_load((ROOT / "CITATION.cff").read_text())


def check_record(directory, filename):
    record = json.loads((directory / filename).read_text())
    require(record["status"] == "passed", f"Record failed: {filename}")
    require(record.get("source_sha256"), f"Source inventory missing: {filename}")
    for name, expected in record["source_sha256"].items():
        require(digest(directory / name) == expected, f"Stale source hash: {name}")
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous-archive", type=Path,
                        default=ROOT.parent / "Informational-Cyclic-Cosmology-v0.3.0.zip")
    parser.add_argument("--archive", type=Path)
    args = parser.parse_args()
    paper = (ROOT / "PAPER.md").read_text()
    cff = citation()
    require(cff["version"] == cff["preferred-citation"]["version"] == "0.3.1", "Version mismatch")
    require(str(cff["date-released"]) == "2026-11-06", "Release date mismatch")
    require(cff["license"] == "CC-BY-4.0", "License changed")
    require(cff["doi"] == "10.5281/zenodo.21115416", "Concept DOI changed")
    require(cff["authors"][0]["orcid"] == "https://orcid.org/0009-0008-1618-6619", "ORCID changed")
    require("Version: 0.3.1\n" in paper and "Release date: 6 November 2026\n" in paper, "Paper metadata mismatch")
    require(digest(args.previous_archive) == PREVIOUS_ZIP, "Previous archive changed")
    require(digest(ROOT / "Informational-Cyclic-Cosmology-v0.3.0.pdf") == PREVIOUS_PDF, "Previous PDF changed")
    with zipfile.ZipFile(args.previous_archive) as previous:
        old = previous.read("PAPER.md").decode()
    require(section(old, "## 1. Core Postulates", "## 8. Working Summary") ==
            section(paper, "## 1. Core Postulates", "## 8. Working Summary"), "Sections 1-7 changed")
    require(section(old, "## Appendix A.", "## References") ==
            section(paper, "## Appendix A.", "## Appendix F."), "Appendices A-E changed")
    require(hashlib.sha256(section(paper, "## Appendix F.", "## Appendix G.").encode()).hexdigest()
            == UNCHANGED_APPENDIX_F, "Appendix F changed from the 4 November unpublished draft")
    pdf = ROOT / "Informational-Cyclic-Cosmology-v0.3.1.pdf"
    require(pdf.read_bytes() == (ROOT / "output/pdf" / pdf.name).read_bytes(), "PDF copies differ")
    qa = json.loads((ROOT / "tmp/pdfs/v031/qa/qa.json").read_text())
    require(qa["pdf_sha256"] == digest(pdf) and qa["source_sha256"] == digest(ROOT / "PAPER.md"), "Stale PDF QA")
    require(not qa["margin_outliers"], "Unexplained PDF outliers")
    numeric = check_record(ROOT / "research/v031", "release-check-record.json")
    spec = importlib.util.spec_from_file_location("access_diagnostics", ROOT / "research/v031/access/run_checks.py")
    access_runner = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(access_runner)
    access = json.loads((ROOT / "research/v031/access-check-record.json").read_text())
    access_runner.validate_provenance()
    access_runner.validate_record_hashes(access)
    require(access["status"] == "passed" and all(s["status"] == "passed" for s in access["suites"].values()),
            "Access diagnostic record failed")
    lean = check_record(ROOT / "research/v031/lean", "verification-record.json")
    require(len(numeric["suites"]) == 3, "Expected three numerical/scalar diagnostic suites")
    require(lean.get("theorem_count") == len(lean.get("axioms", {})) == 33,
            "Lean declaration inventory mismatch")
    require(lean.get("false_controls_rejected") == 6, "Lean false-control count mismatch")
    for declaration, axioms in lean["axioms"].items():
        require(set(axioms) <= {"propext", "Classical.choice", "Quot.sound"},
                f"Unexpected Lean axiom: {declaration}")
    for name, expected in lean.get("analytic_reference_sha256", {}).items():
        require(digest(ROOT / name) == expected, f"Stale Lean analytic reference: {name}")
    for kind in ("mathematical", "physics"):
        review = (ROOT / f"feedback/v0.3.1-pdf-{kind}-review.md").read_text()
        require(digest(pdf) in review, f"Review does not identify final PDF: {kind}")
    result = {"status": "passed", "version": "0.3.1", "pdf_sha256": digest(pdf),
              "paper_sha256": digest(ROOT / "PAPER.md"), "pages": qa["pages"],
              "core_sections_and_old_appendices_unchanged": True,
              "diagnostic_suites": len(numeric["suites"]), "lean_declarations": len(lean["axioms"]),
              "access_diagnostic_suites": len(access["suites"]),
              "appendix_f_preserved_from_unpublished_draft": True,
              "scope": "Metadata, source and evidence hashes; not independent mathematical/physical certification."}
    if args.archive:
        with zipfile.ZipFile(args.archive) as archive:
            require(archive.testzip() is None, "ZIP CRC error")
            manifest = json.loads(archive.read("ARCHIVE_MANIFEST.json"))
            require(manifest["version"] == "0.3.1", "Archive version mismatch")
            require(set(archive.namelist()) == set(manifest["files"]) | {"ARCHIVE_MANIFEST.json"}, "Manifest membership mismatch")
            for name, metadata in manifest["files"].items():
                data = archive.read(name)
                require(hashlib.sha256(data).hexdigest() == metadata["sha256"], f"Archive checksum: {name}")
                require(data == (ROOT / name).read_bytes(), f"Stale archive entry: {name}")
                parts = Path(name).parts
                require(not set(parts).intersection({".lake", ".git", "tmp", "output", "verification-output",
                                                    "__MACOSX", ".DS_Store"})
                        and not any(p.startswith("._") for p in parts), f"Excluded archive entry: {name}")
        result.update(archive_sha256=digest(args.archive))
    output = ROOT / "research/v031/verification-output"
    output.mkdir(exist_ok=True)
    (output / "release-validation.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
