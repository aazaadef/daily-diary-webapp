# Python Processing Engine

## Recommended Technology

Python stack:

- pandas
- openpyxl
- numpy (optional)

These libraries provide robust Excel processing capabilities.

---

## Responsibilities

The processing engine must:

1. Load detailed interaction dataset
2. Load metadata dataset
3. Validate required columns
4. Normalize identifiers
5. Merge metadata with interaction data
6. Compute behavior statistics
7. Generate Daily Diary output dataset

---

## Design Principles

The processing engine must be:

- Independent from UI
- Independent from web framework
- Easily testable
- Deterministic

---

## Output Format

The output must be an Excel file:

DailyDiary.xlsx

The column structure must match the schema defined in the sample output file.