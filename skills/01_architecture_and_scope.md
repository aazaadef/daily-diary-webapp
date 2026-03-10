# Architecture and Scope

## System Goal

Build a web-based system that generates a **Daily Diary Excel file**
from two input Excel datasets.

The system must:

- Accept two Excel files
- Ask the user for two parameters (Country and Group)
- Generate a structured Daily Diary Excel output

End users must **not install any software**.

---

## System Architecture

Browser (User)
↓
Web Interface
↓
Backend API
↓
Python Processing Engine
↓
Generated Excel Output

---

## Responsibilities by Layer

### Web Interface

Responsibilities:

- File upload
- Input parameters (Country, Group)
- Trigger processing
- Download result

---

### Backend API

Responsibilities:

- Receive uploaded files
- Validate inputs
- Pass files to processing engine
- Return generated file

---

### Processing Engine

Responsibilities:

- Read Excel files
- Validate column schema
- Merge metadata
- Compute behavioral data
- Generate Daily Diary output