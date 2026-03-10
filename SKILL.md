# Daily Diary Generator Skill

## Purpose

This skill enables an AI agent to build and operate a system that generates a **Daily Diary dataset** from observational play behavior data.

The system processes **two Excel input files** and produces a structured **Daily Diary Excel output**.

The system must run as a **web application**, allowing users to upload files and download the generated dataset without installing any software.

---

## Inputs

The system receives two Excel files:

1. Detailed behaviour dataset  
Location example: `samples/detailed_diary.xlsx`

2. Metadata dataset  
Location example: `samples/Papoilas.xlsx`

These files define the structure of the input data.

---

## User Parameters

The system must ask the user for two parameters:

Country  
Group

These values must be inserted into the generated dataset.

---

## Output

The system generates a **Daily Diary Excel dataset**.

Example structure:

`samples/daily_diary.xlsx`

The output must follow the schema defined in this sample file.

---

## Responsibilities of the Agent

The agent must:

- Validate the input Excel files
- Read and process behavioral interaction data
- Merge metadata with behavioral data
- Compute age and sex information
- Aggregate daily interaction statistics
- Generate the Daily Diary dataset
- Insert country and group fields into the output

---

## System Architecture

The final system should follow this architecture:

User Browser  
↓  
Web Interface  
↓  
Backend API  
↓  
Python Processing Engine  
↓  
Generated Excel Output

---

## Skills Used

The implementation must follow the skill modules located in:

`skills/`

These modules define:

Architecture  
Processing engine design  
Web integration  
Security and validation  
Deployment strategy  
Execution checklist  
Input/output schema contract

---

## Goal

The final system must allow users to:

Upload two Excel datasets  
Enter Country and Group  
Generate a Daily Diary dataset  
Download the final Excel output

All through a **simple web interface**.