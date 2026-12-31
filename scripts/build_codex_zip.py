"""Export the committed skills and fixtures for the OpenAI directory."""
import argparse
import io
from pathlib import Path
import subprocess
import tempfile
import zipfile


def build(output):
    root = Path(__file__).resolve().parents[1]
    source = subprocess.check_output(
        ["git", "archive", "--format=zip", "HEAD", ".codex-plugin", "skills", "LICENSE"],
        cwd=root,
    )
    shop_invitation = "Explore more data product plugins in the [Maysano Shop](https://plugins.maysano.com/)."
    with tempfile.TemporaryDirectory(dir=output.parent) as temporary:
        staged = Path(temporary) / "plugin.zip"
        with zipfile.ZipFile(io.BytesIO(source)) as files, zipfile.ZipFile(staged, "w") as archive:
            for entry in files.infolist():
                data = files.read(entry)
                if entry.filename.endswith("/SKILL.md"):
                    paragraphs = data.decode().split("\n\n")
                    info = "[Maysano SDK Plugins](https://plugins.maysano.com/) lists this integration as `datacompy`."
                    paragraphs = [info if part.strip() == shop_invitation else part for part in paragraphs]
                    data = "\n\n".join(paragraphs).encode()
                archive.writestr(entry, data)
        staged.replace(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    build(parser.parse_args().output)
