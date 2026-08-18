# Evidence Acquisition Record

## Case Information

- Case ID: OPS-2026-001
- Investigation: Operation Phantom Swipe
- Investigator: Investigator-01
- Acquisition Date: 2026-08-18
- Evidence Type: Simulated digital evidence
- Purpose: Academic digital-forensics investigation

## Evidence Item 01

- Evidence ID: OPS-DEV-001
- Device: Simulated ATM Magnetic-Stripe Skimmer
- Source: ATM Terminal 17
- Condition at Seizure: Powered off
- Acquisition Method: Simulated forensic file acquisition
- Write Protection: Simulated write-blocker procedure
- Evidence Integrity: SHA-256 hashing
- Status: Acquired

### Handling Procedure

The simulated skimmer was treated as digital evidence. The device
was considered powered off at the time of seizure. In a real forensic
investigation, a hardware write blocker would be used when accessing
storage media to prevent modification of the original evidence.

For this academic simulation, the evidence files represent a
forensically acquired copy rather than an actual physical device.

---

## Evidence Item 02

- Evidence ID: OPS-DEV-002
- Device: Simulated Android Smartphone
- Source: Suspect possession
- Condition at Seizure: Powered on
- Acquisition Method: Simulated forensic file acquisition
- Write Protection: Simulated controlled acquisition
- Evidence Integrity: SHA-256 hashing
- Status: Acquired

### Handling Procedure

The simulated smartphone evidence was preserved as a forensic
working copy. In a real investigation, investigators would document
the device state, isolate network connectivity where appropriate,
and use validated forensic acquisition procedures.

No modifications were intentionally made to the simulated source
evidence during this exercise.

---

## Integrity Verification

SHA-256 hashes will be calculated for the acquired evidence files.

The generated hashes provide integrity values that can later be
used to determine whether an evidence file has changed.

The hash values are stored separately in:

`hashes/SHA256_hashes.txt`

## Important Note

All evidence in this repository is fictional and was generated
specifically for academic purposes. No real payment-card,
authentication, or personally identifiable information is included.