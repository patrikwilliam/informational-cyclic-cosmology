"""Check v0.3.2 release consistency, not scientific correctness or peer review."""

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[2]
VERSION = "0.3.2"
OLD_PAPER = "a369bfe8c63eb41275b5ed78df98349aaa23b0acfa99b66c23dc1f495b66131c"
OLD_PDF = "6738efdb40fd2eec014fd56034f62c1ad7c360fc3f5a9c3c22a06f7113805457"
OLD_ZIP = "88bdd43c093e47532223329073b762412c0daf0eb51f81ff70e281a8f6e0082d"
# Exact accepted spans after the 20 November prepublication review.
REVIEWED_CORE = "77da4626cc274eb01bcf3b1d5a1f8aa93e0b357cc80e2723c5087c9d21f68c1c"
REVIEWED_A_G = "7d340c2b0205e63178069897a92f8bdd545de4fc5e3e4057ada8fa7d79f1525c"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def section(text, start, end):
    return text.split(start, 1)[1].split(end, 1)[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path)
    args = parser.parse_args()
    paper_bytes = (ROOT / "PAPER.md").read_bytes()
    paper = paper_bytes.decode()
    pdf_path = ROOT / f"Informational-Cyclic-Cosmology-v{VERSION}.pdf"
    pdf = pdf_path.read_bytes()
    cff_text = (ROOT / "CITATION.cff").read_text()
    try:
        import yaml
    except ImportError:
        # macOS ships a YAML parser through Ruby; no environment install needed.
        parsed = subprocess.run(
            ["ruby", "-ryaml", "-rjson", "-e",
             "puts JSON.generate(YAML.safe_load(STDIN.read))"],
            input=cff_text, text=True, capture_output=True, check=True, timeout=30)
        cff = json.loads(parsed.stdout)
    else:
        cff = yaml.safe_load(cff_text)
    require(cff["version"] == VERSION, "CFF version mismatch")
    require(str(cff["date-released"]) == "2026-11-11", "CFF date mismatch")
    require(cff["preferred-citation"]["version"] == VERSION, "Preferred citation mismatch")
    require(cff["doi"] == cff["preferred-citation"]["doi"] == "10.5281/zenodo.21115416",
            "Concept DOI changed")
    require(cff["license"] == "CC-BY-4.0", "License changed")
    require(cff["authors"][0]["orcid"] == "https://orcid.org/0009-0008-1618-6619", "ORCID changed")
    for label in ("Version: 0.3.2", "Release date: 11 November 2026",
                  "Author: Patrik William Pustejovsky", "## Appendix H."):
        require(label in paper, f"Missing manuscript metadata: {label}")
    readme = (ROOT / "README.md").read_text()
    require("This is version 0.3.2." in readme, "README version mismatch")
    require("Release date: 11 November 2026." in readme, "README date mismatch")
    require(pdf == (ROOT / "output/pdf" / pdf_path.name).read_bytes(), "Root/output PDF mismatch")
    qa = json.loads((ROOT / "tmp/pdfs/v032/qa/qa.json").read_text())
    require(qa["source_sha256"] == sha(paper_bytes), "PDF QA source is stale")
    require(qa["pdf_sha256"] == sha(pdf), "PDF QA artifact is stale")
    require(not qa["margin_outliers"], "Unresolved PDF margin outlier")
    supplement = ROOT / "research/v032"
    build = json.loads((supplement / "pdf-build-record.json").read_text())
    require(build["source_sha256"] == sha(paper_bytes) and build["pdf_sha256"] == sha(pdf),
            "Retained PDF build record is stale")
    require(build["builder_sha256"] == sha((supplement / "build_pdf.cjs").read_bytes()),
            "PDF builder differs from retained record")
    numeric = json.loads((supplement / "release-check-record.json").read_text())
    require(numeric["status"] == "passed" and numeric["assertions_enabled"], "Diagnostics did not pass")
    require(not numeric["lean_executed"], "Numeric runner incorrectly claims Lean execution")
    for name, digest in numeric["source_sha256"].items():
        require(sha((supplement / name).read_bytes()) == digest, f"Stale diagnostic input: {name}")
    for name, suite in numeric["suites"].items():
        require(suite["status"] == "passed" and suite["baseline_comparison"] == "passed",
                f"Diagnostic suite did not pass: {name}")
    lean_root = supplement / "lean"
    lean = json.loads((lean_root / "verification-record.json").read_text())
    spec = importlib.util.spec_from_file_location("icc_v032_lean_checks", lean_root / "verify.py")
    formal = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(formal)
    require(lean["status"] == "passed" and lean["theorem_count"] == 65,
            "Missing expected scoped Lean verification")
    require(lean["false_controls_rejected"] == 2, "Lean false controls incomplete")
    require(lean["lean_version"].startswith("Lean (version 4.24.0,"), "Lean version mismatch")
    require({name: item["revision"] for name, item in lean["dependencies"].items()} ==
            formal.PINNED_REVISIONS, "Lean dependency inventory mismatch")
    formal.validate_manifest(json.loads((lean_root / "lake-manifest.json").read_text()))
    expected_lean = {f"{name}.lean" for name in formal.MODULES + formal.NEGATIVES} | {"Audit.lean"}
    require({p.name for p in lean_root.glob("*.lean")} == expected_lean, "Unexpected Lean module inventory")
    expected_sources = expected_lean | {
        "lakefile.toml", "lake-manifest.json", "lean-toolchain",
        "verify.py", "test_verify.py", "README.md", ".gitignore"}
    require(set(lean["source_sha256"]) == expected_sources, "Lean source inventory incomplete")
    for name, digest in lean["source_sha256"].items():
        require(sha((lean_root / name).read_bytes()) == digest, f"Stale Lean source: {name}")
    require(set(lean["analytic_reference_sha256"]) == set(formal.ANALYTIC_REFERENCES),
            "Lean analytic-reference inventory incomplete")
    for name, digest in lean["analytic_reference_sha256"].items():
        require(sha((ROOT / name).read_bytes()) == digest, f"Stale Lean reference: {name}")
    require((lean_root / "IccStatistical.lean").read_bytes() ==
            (ROOT / "research/v030/lean/IccStatistical.lean").read_bytes(),
            "Copied statistical module changed")
    inventory = {module: formal.source_inventory((lean_root / f"{module}.lean").read_text(),
                 module, formal.MODULES[:index]) for index, module in enumerate(formal.MODULES)}
    require(lean["theorems_by_module"] == inventory, "Lean theorem inventory differs from sources")
    require((lean_root / "Audit.lean").read_text() == formal.render_audit(inventory),
            "Lean audit script differs from source inventory")
    require(lean["copied_modules"] == formal.copied_module_inventory(lean_root, ROOT),
            "Lean copied-module record mismatch")
    audited = {name for names in inventory.values() for name in names}
    require(len(audited) == 65 and audited == set(lean["axioms"]), "Lean audit incomplete")
    require(all(set(axioms) <= formal.ALLOWED_AXIOMS
                for axioms in lean["axioms"].values()), "Unexpected logical dependency")
    steps = {item["name"]: item for item in lean["steps"]}
    expected_steps = {"version", "audit", *formal.NEGATIVES,
                      *(f"source-{module}" for module in formal.MODULES),
                      *(f"{action}-{dependency}-{when}" for action in
                        ("revision", "clean", "untracked", "files") for dependency in
                        formal.PINNED_REVISIONS for when in ("before", "after"))}
    require(len(steps) == len(lean["steps"]) and set(steps) == expected_steps,
            "Lean verification step inventory incomplete")
    for name, step in steps.items():
        negative = name in formal.NEGATIVES
        require(not step["timed_out"] and step["expected_failure"] == negative and
                step["exit_code"] == (1 if negative else 0), f"Lean step did not pass: {name}")
    for discipline in ("mathematical", "physics"):
        review = (ROOT / f"feedback/v0.3.2-{discipline}-review.md").read_text()
        require(sha(paper_bytes) in review, f"Stale {discipline} manuscript review")
    verification = (ROOT / "feedback/v0.3.2-integration-verification.md").read_text()
    require(sha(paper_bytes) in verification and sha(pdf) in verification,
            "Stale integration verification")
    require("Visual inspection completed" in verification, "Missing visual review record")

    historical = {}
    old_pdf = ROOT / "Informational-Cyclic-Cosmology-v0.3.1.pdf"
    if old_pdf.exists():
        require(sha(old_pdf.read_bytes()) == OLD_PDF, "Historical PDF changed")
        historical["v031_pdf"] = "byte-identical"
    old_archive = ROOT.parent / "Informational-Cyclic-Cosmology-v0.3.1.zip"
    if old_archive.exists():
        require(sha(old_archive.read_bytes()) == OLD_ZIP, "Historical ZIP changed")
        with zipfile.ZipFile(old_archive) as previous:
            before_bytes = previous.read("PAPER.md")
        require(sha(before_bytes) == OLD_PAPER, "Unexpected historical source")
        before = before_bytes.decode()
        require(section(before, "## 1. Core Postulates", "## 3. Algebraic Boundary") ==
                section(paper, "## 1. Core Postulates", "## 3. Algebraic Boundary"),
                "Historical postulates/extensions changed")
        require(section(before, "## Appendix B.", "## References") ==
                section(paper, "## Appendix B.", "## Appendix H."),
                "Historical Appendices B-G changed")
        historical["v031_zip_core_appendices"] = "Sections 1-2 and Appendices B-G byte-identical"
    else:
        historical["v031_zip_core_appendices"] = "not checked; historical ZIP not present"

    require(sha(section(paper, "## 1. Core Postulates", "## 8. Working Summary").encode()) ==
            REVIEWED_CORE, "Sections 1-7 differ from reviewed text")
    require(sha(section(paper, "## Appendix A.", "## Appendix H.").encode()) ==
            REVIEWED_A_G, "Appendices A-G differ from reviewed text")

    archive_report = None
    if args.archive:
        with zipfile.ZipFile(args.archive) as archive:
            names = archive.namelist()
            require(len(names) == len(set(names)), "Duplicate ZIP paths")
            require(archive.testzip() is None, "ZIP CRC failure")
            for name in names:
                parts = Path(name).parts
                require(not Path(name).is_absolute() and ".." not in parts, "Unsafe ZIP path")
                require(not any(p in {".git", ".lake", "__pycache__", "__MACOSX", ".DS_Store",
                                      "node_modules", "verification-output", "tmp", "output"}
                                or p.startswith("._") for p in parts), f"Excluded ZIP path: {name}")
            manifest = json.loads(archive.read("ARCHIVE_MANIFEST.json"))
            require(manifest["version"] == VERSION, "Archive version mismatch")
            require(set(names) == set(manifest["files"]) | {"ARCHIVE_MANIFEST.json"},
                    "Archive membership differs from manifest")
            for name, entry in manifest["files"].items():
                data = archive.read(name)
                require(sha(data) == entry["sha256"] and len(data) == entry["bytes"],
                        f"Manifest mismatch: {name}")
                require(data == (ROOT / name).read_bytes(), f"Archive source is stale: {name}")
            archive_report = {"files": len(names), "sha256": sha(args.archive.read_bytes())}
    subprocess.run(["git", "diff", "--check"], cwd=ROOT, check=True, timeout=30)
    report = {"version": VERSION, "paper_sha256": sha(paper_bytes), "pdf_sha256": sha(pdf),
              "pages": qa["pages"], "diagnostics": list(numeric["suites"]),
              "lean_declarations": lean["theorem_count"],
              "lean_false_controls": lean["false_controls_rejected"],
              "historical": historical, "archive": archive_report,
              "scope": "Metadata, artifact freshness, historical boundaries and archive integrity only."}
    out = ROOT / "research/v032/verification-output/release-validation.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
