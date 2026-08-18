import re
from pathlib import Path
from datetime import datetime, timezone


EVIDENCE_DIR = Path("evidence")
OUTPUT_DIR = Path("extracted_artifacts")


def read_file(file_path):
    return file_path.read_text(encoding="utf-8", errors="ignore")


def write_output(filename, content):
    output_path = OUTPUT_DIR / filename
    output_path.write_text(content, encoding="utf-8")
    print(f"Created: {output_path}")


def search_strings():
    keywords = [
        "CARD-",
        "ATM_SYNC",
        "transaction",
        "synchronized",
        "backup",
        "Delete",
    ]

    results = []

    for file_path in sorted(EVIDENCE_DIR.rglob("*")):
        if not file_path.is_file():
            continue

        text = read_file(file_path)

        for line_number, line in enumerate(text.splitlines(), start=1):
            for keyword in keywords:
                if keyword.lower() in line.lower():
                    results.append(
                        f"{file_path}:{line_number}: "
                        f"[{keyword}] {line.strip()}"
                    )

    content = "\n".join(results)

    write_output(
        "string_search_results.txt",
        "FORENSIC STRING SEARCH RESULTS\n"
        "==============================\n\n"
        + content
        + "\n"
    )


def extract_card_references():
    pattern = r"\bCARD-\d+\b"
    results = set()

    for file_path in sorted(EVIDENCE_DIR.rglob("*")):
        if not file_path.is_file():
            continue

        text = read_file(file_path)
        results.update(re.findall(pattern, text))

    content = (
        "EXTRACTED CARD REFERENCES\n"
        "=========================\n\n"
        + "\n".join(sorted(results))
        + "\n\n"
        "Note: These are fictional identifiers used for this "
        "academic simulation.\n"
    )

    write_output("card_references.txt", content)


def extract_communications():
    source = EVIDENCE_DIR / "suspect_device_02_phone" / "communication_log.txt"

    if not source.exists():
        write_output(
            "communication_artifacts.txt",
            "No communication log found.\n"
        )
        return

    content = (
        "COMMUNICATION ARTIFACTS\n"
        "=======================\n\n"
        + read_file(source)
    )

    write_output("communication_artifacts.txt", content)


def extract_gps():
    source = EVIDENCE_DIR / "suspect_device_02_phone" / "gps_history.txt"

    if not source.exists():
        write_output(
            "gps_artifacts.txt",
            "No GPS history found.\n"
        )
        return

    content = (
        "GPS ARTIFACTS\n"
        "=============\n\n"
        + read_file(source)
    )

    write_output("gps_artifacts.txt", content)


def extract_emails():
    source = EVIDENCE_DIR / "suspect_device_02_phone" / "email_export.txt"

    if not source.exists():
        write_output(
            "email_artifacts.txt",
            "No email export found.\n"
        )
        return

    text = read_file(source)

    email_pattern = (
        r"EMAIL ID:.*?"
        r"(?=\n---|\Z)"
    )

    matches = re.findall(
        email_pattern,
        text,
        flags=re.DOTALL
    )

    content = (
        "EXTRACTED EMAIL ARTIFACTS\n"
        "=========================\n\n"
    )

    if matches:
        content += "\n\n---\n\n".join(
            match.strip() for match in matches
        )
    else:
        content += "No email artifacts extracted."

    content += (
        "\n\nNote: Email addresses and messages are fictional."
    )

    write_output("email_artifacts.txt", content)


def extract_metadata():
    lines = [
        "FILE METADATA REPORT",
        "====================",
        "",
        f"Analysis time (UTC): "
        f"{datetime.now(timezone.utc).isoformat()}",
        "",
    ]

    for file_path in sorted(EVIDENCE_DIR.rglob("*")):
        if not file_path.is_file():
            continue

        stat = file_path.stat()

        lines.extend([
            f"File: {file_path}",
            f"Size: {stat.st_size} bytes",
            f"Modified: "
            f"{datetime.fromtimestamp(stat.st_mtime, timezone.utc).isoformat()}",
            f"Readable: Yes",
            "-" * 60,
        ])

    write_output(
        "metadata_report.txt",
        "\n".join(lines) + "\n"
    )


def create_evidence_log():
    artifacts = sorted(
        path.name
        for path in OUTPUT_DIR.iterdir()
        if path.is_file()
    )

    content = """# Forensic Evidence Analysis Log

## Case

- Case ID: OPS-2026-001
- Investigation: Operation Phantom Swipe
- Analysis Type: Simulated forensic media analysis
- Analyst: Investigator-01

## Search Strategy

The simulated evidence directory was searched recursively.

The analysis included:

1. Keyword/string searching
2. Fictional card-reference extraction
3. Communication-log extraction
4. GPS-coordinate extraction
5. Email extraction
6. Basic file metadata collection

## Extracted Artifacts

"""

    for index, artifact in enumerate(artifacts, start=1):
        content += f"{index}. `{artifact}`\n"

    content += """
## Interpretation

The extracted artifacts demonstrate how multiple evidence
sources can be correlated during an early-stage digital-forensics
investigation.

The results include transaction references, communication data,
GPS information, email records, and file metadata.

These artifacts are simulated and do not represent real victims,
financial accounts, or stolen credentials.

## Integrity

The original simulated evidence files were not modified by the
analysis script. Analysis results were written to the
`extracted_artifacts/` directory.
"""

    write_output("evidence_log.md", content)


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    search_strings()
    extract_card_references()
    extract_communications()
    extract_gps()
    extract_emails()
    extract_metadata()
    create_evidence_log()

    print("\nForensic analysis completed successfully.")
    print(f"Artifacts written to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()