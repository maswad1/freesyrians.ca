"""Exercise the share asset generator without writing to the checkout."""
from pathlib import Path
from shutil import copyfile, copytree
from subprocess import run
from sys import executable
from tempfile import TemporaryDirectory

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
EXPECTED = {
    "favicon-eagle.png": "PNG",
    "favicon-event.png": "PNG",
    "share-main.jpg": "JPEG",
    "share-event-2026.jpg": "JPEG",
}

with TemporaryDirectory() as folder:
    sandbox = Path(folder)
    tooling = sandbox / "codex" / "tooling"
    assets = sandbox / "myfolders" / "assets"
    copytree(ROOT / "myfolders" / "assets" / "images", assets / "images")
    tooling.mkdir(parents=True)
    generator = tooling / "generate-share-assets.py"
    copyfile(ROOT / "codex" / "tooling" / generator.name, generator)
    run([executable, generator], check=True)
    for name, image_format in EXPECTED.items():
        with Image.open(assets / name) as image:
            assert image.format == image_format, name
            image.load()
