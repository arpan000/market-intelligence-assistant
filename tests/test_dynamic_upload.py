import sys
from pathlib import Path

sys.path.append(
    str(
        Path(__file__).resolve().parent.parent
    )
)

from ingestion.process_uploaded_file import (
    process_uploaded_file
)

stored = process_uploaded_file(
    r"uploads\company_reports\microsoft\2025_AnnualReport.docx",
    company="Microsoft",
    category="company_report"
)

print(
    f"\nFINAL STORED: {stored}"
)