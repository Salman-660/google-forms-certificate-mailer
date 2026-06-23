import os
import openpyxl
from dotenv import load_dotenv

from pdf_handler import generate_certificate
from email_handler import EmailDispatcher

# system environment variables 
load_dotenv()

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = os.environ.get("SENDER_EMAIL")
SENDER_PASSWORD = os.environ.get("SENDER_PASSWORD")

EXCEL_FILE = "registrations.xlsx"
TEMPLATE_PDF = "template.pdf"
OUTPUT_DIR = "generated_certificates"

# Calibration
X_COORDINATE = 450
Y_COORDINATE = 240
FONT_SIZE = 32

def main():
    if not SENDER_EMAIL or not SENDER_PASSWORD:
        print("[-] Error: Environmental credentials missing. Check your .env file setup.")
        return

    if not os.path.exists(EXCEL_FILE) or not os.path.exists(TEMPLATE_PDF):
        print(f"[-] Missing execution file paths. Ensure {EXCEL_FILE} and {TEMPLATE_PDF} exist.")
        return

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Open spreadsheet dataset 
    print("[*] Accessing spreadsheet engine parsing matrices...")
    workbook = openpyxl.load_workbook(EXCEL_FILE, data_only=True)
    sheet = workbook.active
    
    headers = [str(cell.value).strip() for cell in sheet[1]]
    
    try:
        name_col_idx = headers.index("Name") + 1  
        email_col_idx = headers.index("Email") + 1
    except ValueError:
        print("[-] Mapping Matrix Fault: Could not locate 'Name' or 'Email' headers in Row 1.")
        return

    total_records = sheet.max_row - 1
    print(f"[+] Successfully loaded {total_records} targets.")
    
    # email network abstraction client object
    dispatcher = EmailDispatcher(SMTP_SERVER, SMTP_PORT, SENDER_EMAIL, SENDER_PASSWORD)

    for row_idx in range(2, sheet.max_row + 1):
        raw_name = str(sheet.cell(row=row_idx, column=name_col_idx).value).strip()
        raw_email = str(sheet.cell(row=row_idx, column=email_col_idx).value).strip()
        
        if raw_name == "None" or raw_email == "None":
            continue
            
        safe_filename = "".join([c for c in raw_name if c.isalnum() or c in (" ", "_", "-")]).strip()
        cert_path = os.path.join(OUTPUT_DIR, f"Certificate_{safe_filename}.pdf")
        
        print(f"\n[{row_idx-1}/{total_records}] Processing workflow for: '{raw_name}'")
        
        try:
            generate_certificate(
                recipient_name=raw_name,
                template_path=TEMPLATE_PDF,
                output_path=cert_path,
                x=X_COORDINATE,
                y=Y_COORDINATE,
                font_size=FONT_SIZE
            )
            print("    [+] PDF Artifact synthesized.")

            dispatcher.send_certificate(
                recipient_email=raw_email,
                recipient_name=raw_name,
                attachment_path=cert_path
            )
            print("    [+] Transmitted across remote network gateway pipeline.")
            
        except Exception as e:
            print(f"    [-] Critical Process Interrupt failure targeting {raw_name}: {e}")

    print("\n[+] Total sequence pipeline terminated successfully.")

if __name__ == "__main__":
    main()