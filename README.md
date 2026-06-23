# Workshop Certificate Automator

A modular Python utility that reads participant registration data from an Excel file (exported from Google Forms), dynamically overlays names onto a certificate PDF template, and sends the personalized certificate directly to each participant via email.

---

## Features

* **Lightweight Excel Parsing:** Uses `openpyxl` directly instead of relying on heavy data-science libraries like `pandas`.
* **Dynamic PDF Merging:** Layers text precisely onto a pre-designed background without degrading image/vector quality.
* **Secure Configuration:** Separates sensitive SMTP credentials from the source code via environment variables.

---

## Installation

Clone this repository and install the verified package dependencies:

```bash
pip install python-dotenv openpyxl reportlab pypdf
```

---

## Project Structure

Ensure your workspace is organized exactly as follows:

```text
workshop/
│
├── .env                  # Created locally (contains your secret credentials)
├── main.py               # Application orchestrator
├── pdf_handler.py        # PDF synthesis module
├── email_handler.py      # SMTP dispatch module
├── template.pdf          # Your blank certificate design (e.g. from Canva)
└── registrations.xlsx    # Excel sheet with participant data
```

---

## Setup & Configuration

### 1. Excel Data Schema

The spreadsheet must contain a header row (Row 1) with the exact case-sensitive column titles `Name` and `Email`. The script dynamically locates these columns, allowing additional fields (like timestamps) to exist anywhere in the sheet.

### 2. Environment Configuration

Create a file named `.env` in the root directory. Populate it with your sender email address and a 16-character Google App Password (do not use your primary account password if 2FA is enabled):

```env
SENDER_EMAIL=your_workshop_email@gmail.com
SENDER_PASSWORD=abcdefghijklmnop
```

### 3. Coordinate Calibration

If your certificate layout differs from standard configurations, open `main.py` and adjust the text rendering anchor boundaries to fit your background template:

```python
X_COORDINATE = 450  # Horizontal text center positioning axis
Y_COORDINATE = 240  # Vertical text baseline positioning axis
FONT_SIZE = 32      # Pt font sizing scale
```

---

## Usage

Execute the master processing pipeline from your terminal:

```bash
python main.py
```

The script will automatically generate the sanitized output files inside a new folder named `generated_certificates/` and dispatch them sequentially over the remote SMTP gateway.
