🚀 Autonomous Insurance Claims Processing Agent
Overview

This project implements a lightweight autonomous agent for processing First Notice of Loss (FNOL) documents.
The system extracts structured information from FNOL files, validates mandatory fields, and routes insurance claims to the appropriate workflow based on predefined business rules.

The solution focuses on clarity, explainability, and deterministic decision-making, which are critical in insurance workflows.

Approach

The agent processes FNOL documents in three stages:

1. Document Parsing

FNOL documents in PDF or TXT format are converted into raw text using a document extraction module.

2. Field Extraction

An AI-assisted extraction approach is used to convert unstructured text into structured claim data such as:

Policy information

Incident details

Claim type

Estimated damage

This improves robustness against variations in document structure and formatting.

3. Validation & Routing

Extracted data is validated against mandatory field requirements.
Claims are then routed using explicit business rules:

Missing mandatory fields → Manual Review

Fraud indicators in description → Investigation Queue

Injury-related claims → Specialist Queue

Estimated damage < 25,000 → Fast-Track

Otherwise → Standard Processing

Each routing decision includes a clear reasoning message to ensure transparency and auditability.

How to Run
Prerequisites

Python 3.8 or higher

Step 1: Clone the Repository
git clone <your-github-repository-url>
cd insurance-claims-agent

Step 2: Install Dependencies
pip install -r requirements.txt

Step 3: Run the Demo (No API Key Required)
python demo.py


This runs a predefined demo that showcases all routing scenarios:

Fast-Track

Specialist Queue

Investigation Queue

Manual Review

Standard Processing

Step 4: Run Actual Processing (Optional)
python src/main.py --batch data/ --output-dir results/


To enable AI-assisted extraction, set the ANTHROPIC_API_KEY as an environment variable or in a .env file.

Output Format

The agent produces a JSON output with the following structure:

{
  "extractedFields": {},
  "missingFields": [],
  "recommendedRoute": "",
  "reasoning": ""
}

Project Structure
insurance-claims-agent/
│
├── src/
│   ├── main.py
│   ├── pdf_extractor.py
│   ├── field_extractor.py
│   └── validator.py
│
├── data/
│   ├── sample_fnol_1.txt
│   ├── sample_fnol_2.txt
│   ├── sample_fnol_3.txt
│   ├── sample_fnol_4.txt
│   └── sample_fnol_5.txt
│
├── demo.py
├── requirements.txt
├── .env.example
└── README.md