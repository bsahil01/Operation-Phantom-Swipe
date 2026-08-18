from pathlib import Path
import zipfile
import tempfile


ARCHIVE = Path("cryptography/password_protected_evidence.zip")
WORDLIST = Path("cryptography/test_dictionary.txt")
OUTPUT = Path("cryptography/cracking_results.txt")


def main():
    if not ARCHIVE.exists():
        raise FileNotFoundError(f"Archive not found: {ARCHIVE}")

    if not WORDLIST.exists():
        raise FileNotFoundError(f"Wordlist not found: {WORDLIST}")

    passwords = [
        line.strip()
        for line in WORDLIST.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    attempts = 0
    recovered_password = None

    with zipfile.ZipFile(ARCHIVE) as archive:
        members = archive.namelist()

        if not members:
            raise RuntimeError("Archive contains no files.")

        target = members[0]

        for candidate in passwords:
            attempts += 1

            try:
                with tempfile.TemporaryDirectory() as temp_dir:
                    archive.extract(
                        target,
                        path=temp_dir,
                        pwd=candidate.encode("utf-8")
                    )

                recovered_password = candidate
                break

            except (RuntimeError, zipfile.BadZipFile):
                continue

    if recovered_password:
        result = (
            "CONTROLLED DICTIONARY SIMULATION\n"
            "================================\n\n"
            f"Archive: {ARCHIVE}\n"
            f"Target: {target}\n"
            f"Attempts: {attempts}\n"
            f"Password recovered: YES\n"
            f"Recovered test password: {recovered_password}\n\n"
            "This simulation was performed only against fictional "
            "academic evidence created for this repository.\n"
        )
    else:
        result = (
            "CONTROLLED DICTIONARY SIMULATION\n"
            "================================\n\n"
            f"Archive: {ARCHIVE}\n"
            f"Attempts: {attempts}\n"
            "Password recovered: NO\n\n"
            "The supplied test dictionary did not contain the "
            "correct password.\n"
        )

    OUTPUT.write_text(result, encoding="utf-8")
    print(result)


if __name__ == "__main__":
    main()