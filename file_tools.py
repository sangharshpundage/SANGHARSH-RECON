import hashlib
from pathlib import Path

def sha256_file(path):
    file_path = Path(path).expanduser()
    if not file_path.is_file():
        print("File not found.")
        return
    digest = hashlib.sha256()
    with file_path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    print("\nFile:", file_path)
    print("SHA-256:", digest.hexdigest())
