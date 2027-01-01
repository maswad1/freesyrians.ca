"""Create a clean GitHub Pages artifact from deployable files."""
from pathlib import Path, PurePosixPath
from shutil import copyfile, rmtree

CODEX = Path(__file__).resolve().parents[1]
DIST = CODEX / "dist"
SOURCE = CODEX / "src"
ASSETS = CODEX.parent / "myfolders" / "assets"
DEPLOYMENT = CODEX / "deployment"
SITE_SUFFIXES = {".html", ".css", ".js"}


def build():
    files = {
        path.relative_to(SOURCE): path
        for path in SOURCE.rglob("*")
        if path.is_file() and path.suffix in SITE_SUFFIXES
        and not any(part.startswith(".") for part in path.relative_to(SOURCE).parts)
    }
    files[Path("CNAME")] = DEPLOYMENT / "CNAME"
    for line in (DEPLOYMENT / "public-assets.txt").read_text().splitlines():
        asset = PurePosixPath(line)
        if not asset.parts or asset.is_absolute() or any(part.startswith(".") for part in asset.parts):
            raise ValueError(f"Invalid public asset path: {line!r}")
        files[Path("assets") / asset] = ASSETS / asset

    for source in files.values():
        if not source.is_file() or source.absolute() != source.resolve():
            raise ValueError(f"Missing file or symlink in public inputs: {source}")

    if DIST.exists():
        rmtree(DIST)
    for relative, source in files.items():
        target = DIST / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        copyfile(source, target)
    print(f"Built {len(files)} files in {DIST}")


if __name__ == "__main__":
    build()
