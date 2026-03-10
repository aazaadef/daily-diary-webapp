# Daily Diary Generator – Antigravity Skill Package

## Overview

This project provides an **AI-ready skill package for Antigravity** to generate a **Daily Diary dataset** from observational play behavior data.

The system processes **two Excel input files** and generates a structured **Daily Diary Excel output**.

The system is designed to work as a **web application**, allowing users to upload files and generate the dataset **without installing any software**.

---

# System Workflow

1. User opens the web interface
2. User uploads two Excel files:
   - Detailed interaction dataset
   - Metadata dataset
3. User provides two parameters:
   - Country
   - Group
4. The system processes the data
5. The system generates a **Daily Diary Excel file**
6. The user downloads the output file

---

# Input Files

The system requires **two input datasets**.

---

# 1. Detailed Behaviour Dataset

Example file:

`samples/detailed_diary.xlsx`

This dataset contains **event-based behavioral observations**.

Example columns include:

- date
- start time of behaviour
- actor (he/she starts the interaction or action)
- receiver (he/she receives the action)
- target behaviours
- contact play indicator
- object play indicator
- object specification
- play subtype (PF, L, Tk, etc.)
- dyad
- NOTE
- Duration
- Recording Start Time
- Recording Ending Time
- Timestamp start
- Timestamp end

This dataset describes **individual behavioral interactions between children**.

---

# 2. Metadata Dataset

Example file:

`samples/Papoilas.xlsx`

Columns include:

- Nº
- Name
- Data de nascimento
- Gender
- Code

This dataset provides **participant metadata**, including:

- child identifier
- birth date
- gender
- internal code

This information is used to calculate:

- actor sex
- receiver sex
- actor age in months
- receiver age in months

---

# Output File

The system generates the following dataset:

`samples/daily_diary.xlsx`

This file defines the **expected structure of the Daily Diary dataset**.

Key columns include:

- date
- actor
- receiver
- dyad
- actor sex
- receiver sex
- actor age (months)
- receiver age (months)
- kinship
- observation minutes
- aggression counts
- social play counts
- solitary play counts
- affiliation behaviours
- country
- group

The **country** and **group** fields are provided by the user during processing.

---

# User Parameters

The system asks the user to provide:

- Country
- Group

These parameters are inserted into the final dataset.

---

# System Architecture


User Browser
│
▼
Web Interface
│
▼
Backend API
│
▼
Python Processing Engine
│
▼
Generated Excel Output


---

# Processing Logic

The processing engine performs the following steps:

1. Load detailed behavioral dataset
2. Load metadata dataset
3. Validate required columns
4. Normalize actor and receiver identifiers
5. Match metadata codes with actor and receiver
6. Compute age in months
7. Compute daily interaction statistics
8. Aggregate behavioral counts by dyad
9. Insert country and group parameters
10. Generate Daily Diary output dataset

---

# Technology Stack

Recommended stack:

Processing Engine  
Python  
pandas  
openpyxl  

Backend API  
FastAPI or Node.js  

Frontend  
HTML + JavaScript  
or React  

Deployment  
Docker  
Cloud server  
University research server  

---

# Project Structure


DailyDiary_Antigravity/

README.md
SKILL.md

skills/
01_architecture_and_scope.md
02_python_processing_engine.md
03_web_ui_and_node_integration.md
04_security_validation_observability.md
05_deployment_and_zero_install_delivery.md
06_execution_checklist.md
07_sample_data_and_input_output_contract.md

docs/
architecture_notes.md
api_contract.md
validation_rules.md

prompts/
implementation_prompt.md

samples/
detailed_diary.xlsx
Papoilas.xlsx
daily_diary.xlsx


---

# Sample Files

The **samples directory** contains example datasets used to define the schema.

These files help the AI system understand:

- input structure
- column naming
- output schema

Only **small anonymized samples** are required.

---

# Usage in Antigravity

To use this package:

1. Upload the entire project folder to Antigravity.
2. Set the **entry skill** to:

`SKILL.md`

The Antigravity agent will use the skills and documentation provided in this package to build the system.

---

# Expected Outcome

After implementation users will be able to:

- Upload two Excel datasets
- Enter Country and Group
- Generate a Daily Diary dataset
- Download the final Excel output

All through a simple web interface.

---

# License

This project is intended for research and academic use.