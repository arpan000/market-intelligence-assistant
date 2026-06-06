import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from ingestion.processors.document_processor import process_document

file_path = "uploads/company_reports/tesla/TSLA-Q1-2026-Update.pdf"

text = process_document(file_path)

print(text[:500])