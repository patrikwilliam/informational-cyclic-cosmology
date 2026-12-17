"""Build a source release with local-link closure and a verified SHA-256 manifest."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import subprocess
from urllib.parse import unquote, urlsplit
import zipfile


ROOT = Path(__file__).resolve().parents[2]
VERSION = "0.3.1"
EXCLUDED = {".git", ".lake", "__pycache__", "node_modules", "tmp", "output",
            "verification-output", "__MACOSX", ".DS_Store"}
SUFFIXES = {".md", ".py", ".json", ".lean", ".toml", ".cjs", ".cff", ".pdf"}


def allowed(path):
    relative = path.relative_to(ROOT)
    return (not path.is_symlink() and not EXCLUDED.intersection(relative.parts)
            and not any(part.startswith("._") for part in relative.parts)
            and (path.suffix in SUFFIXES or path.name in {"LICENSE", ".gitignore", "lean-toolchain"}))


def markdown_links(paths):
    if not paths:
        return {}
    parsed = subprocess.run(
        [os.environ.get("NODE_EXECUTABLE", "node"),
         str(Path(__file__).with_name("extract_markdown_links.cjs"))],
        input=json.dumps([str(p) for p in paths]), text=True,
        capture_output=True, timeout=60, check=True)
    return json.loads(parsed.stdout)


def local_links(path, links):
    if path.suffix != ".md":
        return
    if str(path) not in links:
        links.update(markdown_links([path]))
    for target in links[str(path)]:
        if urlsplit(target).scheme or target.startswith(("#", "//")):
            continue
        name = unquote(target.split("#", 1)[0])
        if not name:
            continue
        resolved = (path.parent / name).resolve()
        if not resolved.is_relative_to(ROOT):
            raise RuntimeError(f"Local link escapes release root: {path}: {target}")
        yield resolved


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=ROOT.parent / f"Informational-Cyclic-Cosmology-v{VERSION}.zip")
    args = parser.parse_args()
    files = {p for p in ROOT.glob("*.md") if allowed(p)}
    files.update(ROOT / name for name in (
        ".gitignore", "LICENSE", "CITATION.cff", f"Informational-Cyclic-Cosmology-v{VERSION}.pdf"))
    for directory in (ROOT / "research", ROOT / "feedback"):
        for current, dirs, names in os.walk(directory, followlinks=False):
            dirs[:] = [name for name in dirs if name not in EXCLUDED
                       and not name.startswith("._") and not (Path(current) / name).is_symlink()]
            files.update(Path(current) / name for name in names if allowed(Path(current) / name))
    links = markdown_links(sorted(p for p in files if p.suffix == ".md"))
    queue = list(files)
    while queue:
        path = queue.pop()
        if not path.is_file() or not allowed(path):
            raise RuntimeError(f"Missing or excluded release input: {path}")
        for target in local_links(path, links):
            if target.is_dir():
                continue
            if not target.is_file() or not allowed(target):
                raise RuntimeError(f"Broken or excluded local link from {path}: {target}")
            if target not in files:
                files.add(target)
                queue.append(target)
    payloads = {p.relative_to(ROOT).as_posix(): p.read_bytes() for p in sorted(files)}
    manifest = {
        "version": VERSION,
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "Publication source, referenced supplements and PDFs; no caches or installed environment.",
        "files": {name: {"sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}
                  for name, data in payloads.items()},
    }
    archive = args.output.resolve()
    archive.parent.mkdir(parents=True, exist_ok=True)
    temporary = archive.with_suffix(".zip.tmp")
    with zipfile.ZipFile(temporary, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as output:
        for name, data in payloads.items():
            output.writestr(name, data)
        output.writestr("ARCHIVE_MANIFEST.json", json.dumps(manifest, indent=2) + "\n")
    with zipfile.ZipFile(temporary) as checked:
        if checked.testzip() is not None:
            raise RuntimeError("ZIP CRC validation failed")
        if len(checked.namelist()) != len(payloads) + 1:
            raise RuntimeError("Unexpected archive membership")
        for name, data in payloads.items():
            if checked.read(name) != data:
                raise RuntimeError(f"Archive mismatch: {name}")
    temporary.replace(archive)
    print(json.dumps({"archive": str(archive), "files": len(payloads) + 1,
                      "bytes": archive.stat().st_size,
                      "sha256": hashlib.sha256(archive.read_bytes()).hexdigest()}, indent=2))


if __name__ == "__main__":
    main()
