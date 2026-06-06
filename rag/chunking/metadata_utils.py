from pathlib import Path


def extract_metadata(file_path):

    path = Path(file_path)

    metadata = {
        "source": path.name,
        "category": "unknown",
        "company": "unknown"
    }

    parts = [p.lower() for p in path.parts]

    if "company_reports" in parts:

        metadata["category"] = "company_report"

        index = parts.index("company_reports")

        if index + 1 < len(parts):
            metadata["company"] = parts[index + 1]

    elif "industry_reports" in parts:

        metadata["category"] = "industry_report"

    elif "research_papers" in parts:

        metadata["category"] = "research_paper"

    return metadata