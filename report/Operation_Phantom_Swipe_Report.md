# Operation Phantom Swipe
## Technical-Legal Digital Forensics Investigation Report

**Assignment:** Assignment 1 – Unit 1: Foundations of Digital Forensics  
**Investigation:** Operation Phantom Swipe  
**Case ID:** OPS-2026-001  
**Investigator:** Investigator-01  
**Investigation Type:** Simulated Academic Digital-Forensics Investigation  
**Date:** 18 August 2026

---

# 1. Executive Summary

Operation Phantom Swipe is a simulated early-phase digital-forensics investigation involving a fictional cross-border ATM skimming and online credit-card fraud operation.

The investigation models three primary criminal activities: ATM skimming, payment-card data theft/cloning, and online financial fraud. Two simulated devices were treated as seized evidence: an ATM magnetic-stripe skimmer and an Android smartphone containing fictional fraudulent-application logs, communication records, GPS history, and email records.

The investigation followed a structured forensic workflow. Simulated evidence was identified and documented, a forensic acquisition procedure was recorded, SHA-256 hashes were generated for the acquired evidence files, and a chain-of-custody record was created. The evidence was then searched using automated Python-based forensic scripts.

The analysis produced multiple fictional artifacts, including card references, communications, GPS records, email records, string-search results, and metadata. A password-protected archive was also created to simulate protected evidence. A controlled dictionary-based password-recovery demonstration was performed against that fictional archive.

The investigation demonstrates how digital evidence can be preserved, examined, correlated, and documented while maintaining an audit trail. It also highlights the additional difficulties that arise when evidence, suspects, infrastructure, financial institutions, and service providers are distributed across multiple jurisdictions.

All evidence in this project is synthetic and was created solely for academic purposes.

---

# 2. Investigation Scenario

The simulated investigation concerns a criminal group suspected of using an ATM skimming device to obtain payment-card information.

The hypothetical sequence is:

1. A skimming device is placed at an ATM.
2. Payment-card information is captured by the device.
3. Captured information is transferred to another device.
4. The information is processed using applications on a suspect smartphone.
5. The information is allegedly used in fraudulent financial activity.
6. Suspects communicate electronically while coordinating activity.
7. Digital location and email records provide additional investigative leads.

The simulated investigation therefore combines physical evidence, digital evidence, communications evidence, location information, and financial-fraud indicators.

---

# 3. Cybercrime Classification

## 3.1 ATM Skimming

ATM skimming is classified as a cyber-enabled financial crime involving the unauthorized acquisition of payment-card information through a technical device.

The simulated skimmer is represented by:

- Evidence ID: OPS-DEV-001
- Device: Simulated ATM magnetic-stripe skimmer
- Serial Number: SKM-PS-4821
- ATM: ATM Terminal 17
- Bluetooth identifier: ATM_SYNC_17

The skimmer configuration and transaction records form the primary evidence associated with this activity.

## 3.2 Payment-Card Data Theft and Cloning

Payment-card data theft involves obtaining and using payment-card information without authorization.

The investigation uses fictional identifiers such as:

- CARD-001
- CARD-002
- CARD-003
- CARD-004
- CARD-005

These identifiers are not real card numbers.

The simulated smartphone contains logs showing transaction batches being imported and synchronized, creating a potential evidentiary relationship between the skimmer and smartphone.

## 3.3 Online Financial Fraud

The third major category is computer-related financial fraud.

The simulated evidence includes application logs, communications, and email records that may support an investigative hypothesis that stolen payment information was being processed for fraudulent activity.

The evidence is not sufficient to establish guilt in a real investigation; rather, it demonstrates the types of artifacts an investigator would correlate during an early-stage examination.

## 3.4 Supporting Digital Evidence

The investigation also contains:

- Communication records
- Email records
- GPS history
- Application logs
- File metadata
- Transaction references

These artifacts may not independently prove the underlying offence, but they can help establish relationships between people, devices, locations, and events.

---

# 4. Digital Footprint

The simulated criminal activity leaves several categories of digital traces.

| Evidence Source | Digital Footprint | Investigative Value |
|---|---|---|
| ATM skimmer | Device ID, configuration, synchronization information | Links device to skimming activity |
| Transaction records | Timestamps, transaction references, ATM ID | Establishes an event timeline |
| Smartphone | Application logs | Shows simulated data-processing activity |
| Communications | Sender, receiver, timestamps, messages | Indicates possible coordination |
| GPS history | Timestamps and coordinates | Allows location correlation |
| Email records | Sender, recipient, subject, body | Provides communication context |
| File metadata | File size and timestamps | Supports timeline construction |
| SHA-256 records | Cryptographic hashes | Supports evidence-integrity verification |

The digital footprint is therefore distributed across several evidence sources rather than being contained within one file.

---

# 5. Evidence Acquisition and Preservation

Two simulated devices were identified.

## Evidence Item 01

**Evidence ID:** OPS-DEV-001  
**Description:** Simulated ATM magnetic-stripe skimmer  
**Condition:** Powered off  
**Source:** ATM Terminal 17

## Evidence Item 02

**Evidence ID:** OPS-DEV-002  
**Description:** Simulated Android smartphone  
**Condition:** Powered on  
**Source:** Suspect possession

The evidence acquisition procedure records the condition of the simulated devices and establishes that analysis should be conducted against a forensic working copy rather than by modifying the original source.

In a real investigation, appropriate forensic acquisition procedures would be selected based on the device and storage technology. Hardware write blockers may be used when examining storage media to reduce the risk of modification.

The project does not represent a physical acquisition. The files contained in the repository are synthetic evidence representing a forensic working copy.

---

# 6. Chain of Custody

A chain-of-custody record was created at:

`chain_of_custody/chain_of_custody.md`

The record documents:

- Evidence identification
- Date and time of handling
- Evidence condition
- Source
- Investigator
- Acquisition
- Hashing
- Storage
- Analysis

The simulated handling sequence is:

```text
Seizure
   ↓
Identification
   ↓
Forensic Acquisition
   ↓
Working Copy
   ↓
SHA-256 Verification
   ↓
Forensic Analysis
   ↓
Evidence Reporting
```

Maintaining this sequence helps demonstrate that the evidence was handled systematically and that subsequent analysis can be associated with documented evidence items.

---

# 7. SHA-256 Evidence Integrity

SHA-256 was used to calculate cryptographic hashes for the simulated acquired evidence.

The hashing script is:

`scripts/generate_hashes.py`

The resulting hash record is:

`hashes/SHA256_hashes.txt`

The hashing process reads the evidence files in binary mode and calculates a SHA-256 digest.

The purpose of the hash is integrity verification.

If an evidence file is modified, its contents will normally produce a different SHA-256 value.

The project therefore separates:

1. Evidence files
2. Hash-generation code
3. Hash results
4. Chain-of-custody documentation

This creates a reproducible integrity-verification process.

---

# 8. Electronic Media Search and Analysis

The forensic analysis was automated using:

`scripts/forensic_search.py`

The search strategy included:

### 8.1 String Searching

The script searches evidence files for investigative terms including:

- CARD-
- ATM_SYNC
- transaction
- synchronized
- backup
- Delete

This demonstrates how investigators can identify potentially relevant strings without manually reviewing every file.

### 8.2 Card Reference Extraction

The script identifies fictional card references matching the pattern:

`CARD-###`

The resulting artifact is:

`extracted_artifacts/card_references.txt`

### 8.3 Communication Extraction

The simulated communication log was extracted into:

`extracted_artifacts/communication_artifacts.txt`

The artifact contains timestamps, sender identifiers, receiver identifiers, and messages.

### 8.4 GPS Extraction

GPS information was extracted into:

`extracted_artifacts/gps_artifacts.txt`

The GPS records can be compared with communication and transaction timestamps to construct a simulated activity timeline.

### 8.5 Email Extraction

The email export was processed into:

`extracted_artifacts/email_artifacts.txt`

The resulting artifacts contain fictional email identifiers, sender and recipient addresses, subjects, and message bodies.

### 8.6 Metadata Analysis

Basic file metadata was collected into:

`extracted_artifacts/metadata_report.txt`

The report records file size and modification timestamps.

---

# 9. Extracted Artifacts

The forensic analysis produced more than the required five artifacts.

The principal outputs are:

1. `card_references.txt`
2. `communication_artifacts.txt`
3. `gps_artifacts.txt`
4. `email_artifacts.txt`
5. `metadata_report.txt`
6. `string_search_results.txt`
7. `evidence_log.md`

These artifacts provide different pieces of information that can be correlated.

For example, a transaction timestamp can be compared with a communication timestamp and GPS location to determine whether the events could form part of a common activity sequence.

Because the data is fictional, these correlations are investigative demonstrations rather than evidence of an actual offence.

---

# 10. Cryptography and Password-Recovery Simulation

A password-protected ZIP archive was created to represent protected digital evidence.

The archive is:

`cryptography/password_protected_evidence.zip`

A controlled test dictionary was created at:

`cryptography/test_dictionary.txt`

The recovery demonstration was implemented using:

`scripts/dictionary_simulation.py`

The simulation tests predefined candidate passwords against the fictional archive.

The password was successfully recovered because the test password was deliberately included in the controlled dictionary.

The result is documented in:

`cryptography/cracking_results.txt`

This demonstrates the difference between a dictionary-based approach and unrestricted password guessing.

---

# 11. Password Strength and Ethical Considerations

The successful recovery of the simulated password demonstrates the weakness of predictable passwords.

Passwords based on:

- common words
- dates
- names
- project names
- predictable patterns

can be easier to guess than long, unpredictable passwords.

Password-recovery tools should only be used against systems or data for which the investigator has appropriate authority.

In a legitimate forensic investigation, investigators should follow applicable legal procedures and organizational policies when accessing protected evidence.

Unauthorized password bypass or access can create legal and privacy issues.

A lawful decryption or access request may therefore be preferable when the relevant authority and circumstances require formal authorization.

The present simulation is restricted to fictional evidence created by the investigator for this academic project.

---

# 12. Legal Framework

## 12.1 Information Technology Act, 2000

Potentially relevant provisions include:

### Section 43

Section 43 addresses specified unauthorized acts involving computer systems and computer resources.

Its relevance depends on the precise technical conduct established by evidence.

### Section 66

Section 66 concerns computer-related offences involving acts referred to under Section 43 when the required dishonest or fraudulent elements are present.

### Section 66C

Section 66C concerns punishment for identity theft involving fraudulent or dishonest use of another person's electronic signature, password, or other unique identification feature.

Its applicability would depend on whether such identifying credentials were actually used.

### Section 66D

Section 66D concerns cheating by personation using a communication device or computer resource.

It may become relevant where computer resources are used to impersonate another person as part of fraudulent conduct.

The IT Act therefore provides cyber-specific provisions that may operate alongside other criminal offences depending on the facts.

---

# 13. IPC Framework Requested by the Assignment

The assignment specifically requests an IPC 1860 mapping.

The historically relevant provisions include:

- Section 379 — theft
- Section 419 — cheating by personation
- Section 420 — cheating and dishonestly inducing delivery of property
- Section 468 — forgery for the purpose of cheating
- Section 471 — using a forged document or electronic record as genuine

These provisions are included because the assignment explicitly requires the IPC framework.

However, the IPC should be treated as the historical framework in a current report because India's principal criminal code has changed.

---

# 14. Current Indian Criminal-Law Framework

The Bharatiya Nyaya Sanhita, 2023 replaced the IPC as India's principal criminal code from 1 July 2024.

Section 112 is particularly relevant to this scenario because its explanation expressly includes theft through card skimming within the examples of theft associated with petty organised crime.

Section 318 concerns cheating.

Section 319 concerns cheating by personation.

Therefore, the current framework should be considered alongside the IT Act when evaluating a modern investigation.

The exact offences that could be charged would depend on facts established by investigators and the applicable statutory requirements.

---

# 15. Budapest Convention

The Budapest Convention provides an international framework for cybercrime, electronic evidence, and international cooperation.

Potentially relevant provisions include:

- Article 2 — Illegal access
- Article 3 — Illegal interception
- Article 6 — Misuse of devices
- Article 7 — Computer-related forgery
- Article 8 — Computer-related fraud

Article 8 is particularly relevant to the simulated online financial-fraud component because it addresses computer-related fraud involving economic benefit or loss.

The Convention can also serve as a framework for international cooperation and electronic-evidence procedures.

India is not listed as a Party to the Budapest Convention. Therefore, this assignment treats the Convention as an international comparative framework rather than directly binding Indian law.

---

# 16. Cross-Border Investigation Challenges

Cross-border cybercrime creates challenges that are not normally present in a single-jurisdiction investigation.

## 16.1 Jurisdiction

A single operation may involve:

- An ATM in one country
- A suspect in another country
- A cloud service in a third country
- A financial institution in another jurisdiction
- Communication infrastructure distributed globally

Determining which jurisdiction can investigate or prosecute specific conduct can therefore become complex.

## 16.2 Electronic Evidence Location

Digital evidence may be distributed across multiple systems and service providers.

Data associated with an account may be stored in a different jurisdiction from the suspect or victim.

Investigators must therefore consider applicable legal processes when obtaining such evidence.

## 16.3 Preservation of Volatile Evidence

Some electronic evidence may be deleted, overwritten, or automatically expired.

Investigators need mechanisms for rapidly preserving relevant information while formal legal processes are initiated.

## 16.4 Mutual Legal Assistance

Obtaining evidence from another country may require formal cooperation mechanisms.

Differences in legal systems, procedural requirements, language, and response times can delay investigations.

## 16.5 Privacy and Legal Safeguards

Cross-border evidence collection must balance investigative needs with privacy, due-process, and other legal safeguards.

## 16.6 Attribution

Technical evidence does not automatically establish who performed an action.

Investigators should correlate:

- Device evidence
- Account information
- Network records
- Communications
- Financial records
- Location information
- Timeline evidence

before reaching attribution conclusions.

---

# 17. Recommended Law-Enforcement SOP Improvements

## 17.1 Standardized Evidence Identification

Every seized device should receive a unique evidence identifier immediately.

The identifier should remain consistent across:

- Seizure records
- Acquisition records
- Hash records
- Analysis reports
- Court documentation

## 17.2 Mandatory Integrity Verification

Forensic working copies should be hashed immediately after acquisition.

Hash values should be stored in an auditable evidence register.

## 17.3 Automated Evidence Processing

Validated scripts can reduce repetitive manual tasks such as:

- Hash calculation
- String searches
- Metadata extraction
- Artifact indexing

Automation should still be accompanied by validation and human review.

## 17.4 Centralized Chain-of-Custody Management

A standardized digital chain-of-custody system should record:

- Who accessed evidence
- When it was accessed
- Why it was accessed
- What operation was performed
- Where the evidence was transferred

## 17.5 Cross-Border Contact Procedures

Law-enforcement organizations should maintain clearly documented procedures for contacting foreign counterparts, service providers, and appropriate legal authorities.

## 17.6 Rapid Preservation Procedures

Investigators should have procedures for requesting preservation of potentially volatile electronic evidence before it is deleted or overwritten.

## 17.7 Specialist Training

Personnel involved in cybercrime investigations should receive regular training in:

- Mobile forensics
- Cloud evidence
- Payment-card fraud
- Cryptography
- Malware analysis
- Digital evidence handling
- International cooperation

## 17.8 Reproducible Investigation Workflows

Investigation scripts should be version-controlled and accompanied by execution instructions.

This allows another authorized investigator to understand how an analysis result was generated.

---

# 18. Evidence-to-Finding Correlation

The simulated investigation demonstrates the following relationships:

```text
ATM Skimmer
     |
     | synchronization
     v
Suspect Smartphone
     |
     +---- Application Logs
     |
     +---- Communications
     |
     +---- Email Records
     |
     +---- GPS History
     |
     v
Forensic Correlation
     |
     v
Timeline + Investigative Leads
```

The relationship between the simulated ATM synchronization identifier `ATM_SYNC_17` and the smartphone application logs provides an example of cross-device correlation.

Similarly, timestamps from communications, GPS records, and transaction data can be compared to identify potentially related events.

These relationships should be treated as investigative leads rather than conclusive proof.

---

# 19. Limitations

This investigation is a controlled academic simulation.

The project does not contain:

- Real victims
- Real payment-card numbers
- Real banking credentials
- Real stolen passwords
- Real private communications
- Real seized devices
- A genuine disk image from a physical device

Consequently, the results demonstrate forensic methodology rather than establishing an actual criminal case.

A real investigation would require validated forensic acquisition hardware and software, appropriate authorization, documented seizure procedures, qualified investigators, and jurisdiction-specific legal processes.

---

# 20. Conclusion

Operation Phantom Swipe demonstrates an early-stage digital-forensics workflow for a simulated cross-border ATM skimming and online financial-fraud investigation.

The investigation classified the simulated criminal activity, documented two suspect devices, generated synthetic evidence, recorded acquisition procedures, calculated SHA-256 hashes, maintained a chain of custody, and performed automated forensic searches.

The analysis produced more than five artifacts and demonstrated how transaction references, communications, email records, GPS information, application logs, and metadata can be correlated.

The cryptography component demonstrated controlled dictionary-based password recovery against fictional protected evidence while emphasizing the ethical and legal requirement for authorization.

The legal analysis demonstrates the interaction between India's cyber-specific IT Act provisions, the historical IPC framework requested by the assignment, the current BNS framework, and the Budapest Convention as an international comparative framework.

The most important operational lesson is that digital investigations require both technical rigor and procedural discipline. Evidence must be preserved, hashed, documented, analyzed reproducibly, and interpreted cautiously. In cross-border cases, these requirements become more challenging because investigators must also coordinate across jurisdictions and legal systems.

A standardized, auditable, and reproducible forensic workflow can improve the reliability of investigations and strengthen the ability of law-enforcement agencies to work effectively with domestic and international partners.

---

# 21. References

1. Government of India. *Information Technology Act, 2000*. India Code.
2. Government of India. *Bharatiya Nyaya Sanhita, 2023*. India Code.
3. Government of India. *Bharatiya Nagarik Suraksha Sanhita, 2023*. India Code.
4. Council of Europe. *Convention on Cybercrime (Budapest Convention)*.
5. Council of Europe. *Cybercrime Convention Committee and Budapest Convention resources*.
6. Operation Phantom Swipe project evidence, acquisition records, hash records, and analysis scripts contained in this repository.

---

# 22. Repository Evidence References

The technical findings in this report correspond to the following repository components:

- `evidence/`
- `extracted_artifacts/`
- `hashes/SHA256_hashes.txt`
- `chain_of_custody/evidence_acquisition.md`
- `chain_of_custody/chain_of_custody.md`
- `scripts/generate_hashes.py`
- `scripts/forensic_search.py`
- `cryptography/password_analysis.md`
- `cryptography/cracking_results.txt`

All repository evidence is synthetic and intended solely for academic demonstration.