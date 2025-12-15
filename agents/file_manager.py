"""
file_manager.py
----------------
Handles file listing, loading, and basic validation for the
Self-Debugging Data Analyst Agent.

Supported file types:
- CSV
- XLSX
- PDF (for data dictionary / context)
"""

import os
import pandas as pd
import pdfplumber
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

# ------------------------------------------------------------
# 🗂️ 1. List available files
# ------------------------------------------------------------
def list_available_files():
    """List all readable files in the data directory."""
    if not DATA_DIR.exists():
        DATA_DIR.mkdir(parents=True, exist_ok=True)
    files = [f.name for f in DATA_DIR.iterdir() if f.is_file()]
    return files


# ------------------------------------------------------------
# 📥 2. Validate file extension
# ------------------------------------------------------------
def validate_file(file_path: str):
    """Ensure the file extension is supported."""
    allowed = [".csv", ".xlsx", ".pdf"]
    ext = os.path.splitext(file_path)[1].lower()

    if ext not in allowed:
        raise ValueError(f"Unsupported file type '{ext}'. Supported: {allowed}")
    return True


# ------------------------------------------------------------
# 📄 3. Load data file into memory
# ------------------------------------------------------------
def load_data(file_path: str):
    """Load a data file as a pandas DataFrame."""
    file_path = Path(file_path)
    validate_file(file_path)
    # file_path = DATA_DIR / file_name

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    ext = file_path.suffix.lower()

    if ext == ".csv":
        df = pd.read_csv(file_path)
    elif ext == ".xlsx":
        df = pd.read_excel(file_path)
    else:
        raise ValueError("This method only supports CSV or XLSX loading.")
    
    return df


# ------------------------------------------------------------
# 📘 4. Read PDF context file (e.g., Data Dictionary)
# ------------------------------------------------------------
def read_pdf(file_name: str):
    """Extract text content from a PDF file."""
    validate_file(file_name)
    file_path = DATA_DIR / file_name

    with pdfplumber.open(file_path) as pdf:
        pages = [page.extract_text() for page in pdf.pages if page.extract_text()]
    return "\n".join(pages)


# ------------------------------------------------------------
# 🧠 5. (Optional) Generate summary for LLM context
# ------------------------------------------------------------
def summarize_dataframe(df: pd.DataFrame, max_rows: int = 5):
    """Summarize structure and sample of the dataset."""
    summary = {
        "columns": list(df.columns),
        "shape": df.shape,
        "head": df.head(max_rows).to_dict(),
        "description": df.describe(include="all").fillna("").to_dict()
    }
    return summary


# ------------------------------------------------------------
# 🧩 Example test
# ------------------------------------------------------------
if __name__ == "__main__":
    print("📂 Available files:", list_available_files())

    try:
        df = load_data("shopping_behavior_data.csv")
        print("✅ Loaded data shape:", df.shape)
        print("🔍 Summary keys:", summarize_dataframe(df).keys())
    except Exception as e:
        print("❌ Error:", e)
