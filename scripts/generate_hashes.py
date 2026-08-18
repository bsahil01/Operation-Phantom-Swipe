import hashlib
from pathlib import Path
from datetime import datetime, timezone


EVIDENCE_DIR = Path("evidence")
HASH_FILE = Path("hashes/SHA256_hashes.txt")


def calculate_sha256(file_path):
    sha256 = hashlib.sha256()

    with file_path.open("rb") as file:
        for chunk in iter(lambda: file.read(8192), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def main():
    evidence_files = sorted(
        path for path in EVIDENCE_DIR.rglob("*")
        if path.is_file()
    )

    HASH_FILE.parent.mkdir(parents=True, exist_ok=True)

    with HASH_FILE.open("w", encoding="utf-8") as output:
        output.write("OPERATION PHANTOM SWIPE\n")
        output.write("SHA-256 EVIDENCE HASH RECORD\n")
        output.write("=" * 70 + "\n")
        output.write(
            f"Generated UTC: "
            f"{datetime.now(timezone.utc).isoformat()}\n\n"
        )

        for file_path in evidence_files:
            file_hash = calculate_sha256(file_path)

            output.write(f"File: {file_path}\n")
            output.write(f"SHA-256: {file_hash}\n")
            output.write("-" * 70 + "\n")

    print(f"Hashed {len(evidence_files)} evidence files.")
    print(f"Hash record written to: {HASH_FILE}")


if __name__ == "__main__":
    main()