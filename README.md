# Intelligent PDF Document Classification System

## Overview

This project automatically classifies PDF documents into predefined categories using Python.

The system reads PDF files from a folder, extracts text, analyzes document content, assigns a category, generates reports, and logs all operations.

---

## Features

* PDF Text Extraction
* Automatic Document Classification
* Confidence Score Calculation
* CSV Report Generation
* PDF Report Generation
* Activity Logging
* Error Handling
* Modular Python Structure

---

## Categories Supported

* Finance
* Legal
* Medical
* Research
* Resume

---

## Project Structure

```text
config/
input_pdfs/
logs/
output/
utils/
    extractor.py
    classifier.py
    logger.py
    output_writer.py
    report_generator.py

main.py
README.md
requirements.txt
```

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Run Project

```bash
python main.py
```

---

## Output Files

### CSV Report

```text
output/classified_documents.csv
```

### PDF Report

```text
output/classification_report.pdf
```

### Log File

```text
logs/app.log
```

---

## Sample Output

| File Name           | Category | Confidence |
| ------------------- | -------- | ---------- |
| invoice.pdf         | Finance  | 92%        |
| legal_agreement.pdf | Legal    | 89%        |
| medical_report.pdf  | Medical  | 95%        |

---

## Technologies Used

* Python
* pdfplumber
* pandas
* reportlab

---

## Author

Akanksha Gupta
