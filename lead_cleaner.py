import csv
import re

def clean_phone(phone: str) -> str:
    """Normalize phone numbers by keeping only digits and leading '+'."""
    if not phone:
        return ""
    cleaned = re.sub(r"[^\d+]", "", phone.strip())
    return cleaned

def is_valid_email(email: str) -> bool:
    """Basic validation for B2B email addresses."""
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return bool(re.match(pattern, email.strip()))

def process_leads(input_file: str, output_file: str) -> None:
    """Read raw leads from CSV, deduplicate by email, and export clean records."""
    seen_emails = set()
    cleaned_rows = []

    with open(input_file, mode="r", encoding="utf-8") as infile:
        reader = csv.DictReader(infile)
        for row in reader:
            email = row.get("email", "").strip().lower()
            if not is_valid_email(email) or email in seen_emails:
                continue

            seen_emails.add(email)
            cleaned_rows.append({
                "name": row.get("name", "").strip().title(),
                "email": email,
                "phone": clean_phone(row.get("phone", "")),
                "company": row.get("company", "").strip()
            })

    if cleaned_rows:
        with open(output_file, mode="w", encoding="utf-8", newline="") as outfile:
            writer = csv.DictWriter(outfile, fieldnames=["name", "email", "phone", "company"])
            writer.writeheader()
            writer.writerows(cleaned_rows)

if __name__ == "__main__":
    print("B2B Lead Cleaner ready. Import process_leads() to sanitize your CSV files.")
