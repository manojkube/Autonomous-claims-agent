# Autonomous Insurance Claims Processing Agent

## Overview
This project implements a lightweight autonomous agent that processes First Notice of Loss (FNOL) insurance documents and recommends a routing decision based on extracted information and business rules.

The system extracts structured claim data from input documents, validates required fields, and routes claims to the appropriate workflow such as fast-track, manual review, investigation, or specialist queue.

The solution is designed to be modular, extensible, and easy to adapt for additional rules or document formats.

---

## Features

### Document Processing
- Supports both TXT and PDF FNOL documents
- Modular reader design for easy extension to additional formats
- Centralized document reader interface

### Field Extraction

#### Policy Information
- Policy Number
- Policyholder Name
- Effective Dates

#### Incident Information
- Date
- Time
- Location
- Description

#### Involved Parties
- Claimant
- Third Parties
- Contact Details

#### Asset Details
- Asset Type
- Asset ID
- Estimated Damage

#### Other Mandatory Fields
- Claim Type
- Attachments
- Initial Estimate

---

## Structured Data Representation
Extracted information is organized into a hierarchical dictionary grouped by logical sections such as Policy Information, Incident Information, Involved Parties, Asset Details, and Mandatory Fields.

This structured representation improves readability and allows independent validation and routing logic to operate on clearly defined sections of claim data. It also enables easy extension with additional fields in the future without modifying existing logic.

---

## Validation Engine

### Mandatory fields considered
- Policy Number
- Claim Type
- Estimated Damage
- Description
- Contact Details

If any critical information is missing, the claim is routed for manual review.

---

## Intelligent Routing Engine
Claims are routed using priority-based rule evaluation:

- Fraud-related keywords in description → Investigation
- Missing mandatory fields → Manual Review
- Injury claims → Specialist Queue
- Estimated damage below threshold → Fast Track
- Otherwise → Standard Review

---

## Extensible Routing Design
The routing engine follows a modular rule-based architecture where each business rule is implemented as an independent function evaluated based on priority.

New business rules can be added by defining a new rule function and appending it to the routing rule list without modifying existing logic.

---

## Structured JSON Output
Final output includes:
- Extracted structured fields
- Missing fields
- Recommended routing decision
- Reasoning for decision

Output is printed in JSON format and also saved to `output.json`.

---

## Input
The agent accepts FNOL documents in TXT or PDF format.

Currently, the sample file `sample_claim.txt` is used as input.  
You can replace this file with any FNOL document and update the file path in `main.py` to test different inputs.

---

## Project Structure
Autonomous-claims-agent/
│
├── main.py
├── extract.py
├── validator.py
├── router.py
├── file_reader.py
├── readers/
│ ├── pdf_reader.py
│ ├── text_reader.py
│ └── init.py
├── sample_claim.txt
├── output.json
├── requirements.txt
└── README.md


---

## How to Run

Install dependencies:


Run the agent:


Output:
- JSON printed in terminal
- output.json generated in project folder

---

## Assumptions
- Provided ACORD PDF appears to be a template form without filled values
- Sample filled FNOL text documents used for testing
- Mandatory fields inferred based on routing requirements

---

## Future Improvements
- OCR support for scanned PDFs
- ML-based claim classification
- Configurable rule engine
- REST API integration
- Web interface for claim submission

---

## Author
Assessment submission – Autonomous Claims Processing Agent
