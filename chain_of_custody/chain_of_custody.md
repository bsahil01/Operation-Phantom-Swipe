# Operation Phantom Swipe
# Chain of Custody Record

## Case Information

| Field | Value |
|---|---|
| Case ID | OPS-2026-001 |
| Investigation Name | Operation Phantom Swipe |
| Investigation Type | Simulated Digital Forensics Investigation |
| Investigator | Investigator-01 |
| Acquisition Date | 2026-08-18 |
| Evidence Classification | Simulated Academic Evidence |

---

# Evidence Item 01

## Identification

| Field | Details |
|---|---|
| Evidence ID | OPS-DEV-001 |
| Device | Simulated ATM Magnetic-Stripe Skimmer |
| Serial Number | SKM-PS-4821 |
| Source | ATM Terminal 17 |
| Condition at Seizure | Powered off |
| Acquisition Type | Simulated forensic acquisition |
| Evidence Status | Preserved |

## Initial Handling

The simulated ATM skimmer was documented at the time of seizure.
The device was treated as potential digital evidence and was not
modified during the simulated acquisition process.

In a real investigation, the original storage media would be
protected from modification using an appropriate hardware
write blocker before forensic examination.

A forensic working copy would then be created and analyzed rather
than directly modifying the original evidence.

## Integrity Verification

SHA-256 hashes were calculated for the acquired evidence files.

The complete hash record is maintained in:

`hashes/SHA256_hashes.txt`

---

# Evidence Item 02

## Identification

| Field | Details |
|---|---|
| Evidence ID | OPS-DEV-002 |
| Device | Simulated Android Smartphone |
| Serial Number | PHN-PS-7392 |
| Source | Suspect possession |
| Condition at Seizure | Powered on |
| Acquisition Type | Simulated forensic acquisition |
| Evidence Status | Preserved |

## Initial Handling

The simulated smartphone was documented in its observed state.
For a real investigation, investigators would document the device
condition and use validated forensic acquisition procedures.

The device would be isolated from potential remote modification
where appropriate, while preserving its state according to the
applicable forensic procedure.

The simulated evidence files used in this project represent a
forensic working copy.

---

# Evidence Handling Log

| Entry | Date/Time | Evidence ID | Action | From | To | Purpose | Handler |
|---|---|---|---|---|---|---|---|
| 001 | 2026-08-18 09:00 | OPS-DEV-001 | Seized | ATM Terminal 17 | Investigator-01 | Evidence collection | Investigator-01 |
| 002 | 2026-08-18 09:10 | OPS-DEV-002 | Seized | Suspect possession | Investigator-01 | Evidence collection | Investigator-01 |
| 003 | 2026-08-18 09:30 | OPS-DEV-001 | Acquired | Investigator-01 | Forensic Working Copy | Evidence preservation | Investigator-01 |
| 004 | 2026-08-18 09:35 | OPS-DEV-002 | Acquired | Investigator-01 | Forensic Working Copy | Evidence preservation | Investigator-01 |
| 005 | 2026-08-18 10:00 | OPS-DEV-001 | Hashed | Forensic Working Copy | Evidence Repository | Integrity verification | Investigator-01 |
| 006 | 2026-08-18 10:00 | OPS-DEV-002 | Hashed | Forensic Working Copy | Evidence Repository | Integrity verification | Investigator-01 |

---

# Evidence Integrity Procedure

The following procedure was followed in the simulation:

1. Evidence was identified using a unique evidence ID.
2. The initial condition of each simulated device was documented.
3. A forensic working copy was used for analysis.
4. A write-blocker procedure was simulated for storage-media
   protection.
5. SHA-256 hashes were calculated for acquired evidence files.
6. Hash values were recorded in `hashes/SHA256_hashes.txt`.
7. Analysis is performed against the acquired evidence rather
   than altering the original source.

---

# Write Blocker

A hardware write blocker is a forensic device used to prevent
write operations from modifying digital storage media while the
media is being examined.

Its purpose is to allow investigators to read evidence while
reducing the risk of accidental modification.

For this assignment, the use of a write blocker is simulated.
No physical storage device is being acquired.

---

# Hashing and Integrity

SHA-256 is used to generate a cryptographic hash of each acquired
evidence file.

A hash can be used as an integrity check:

```text
Evidence File
      |
      v
   SHA-256
      |
      v
Hash Value
      |
      v
Compare Later