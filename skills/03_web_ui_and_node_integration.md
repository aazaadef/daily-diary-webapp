# Web UI and Node Integration

## Goal

Provide a **simple web interface** so users can run the system without installing software.

Users should only need a browser.

---

## Option A (Recommended)

Frontend: HTML + JavaScript  
Backend: FastAPI (Python)

Advantages:

- simple
- stable
- minimal infrastructure

---

## Option B

Frontend: React

Backend:

Node.js (Express)

Processing:

Python service

Workflow:

User
↓
Upload files
↓
Node API
↓
Python processing engine
↓
Output Excel
↓
Download

---

## UI Requirements

The UI must allow users to:

Upload Detailed Excel file

Upload Metadata Excel file

Enter parameters:

Country  
Group

Press button:

Generate Daily Diary

Download generated Excel output