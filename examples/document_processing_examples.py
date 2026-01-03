"""
Document Processing Examples
============================
Examples for processing PDFs, Word documents, Excel files, and more.
"""

from pathlib import Path
import pandas as pd

# =============================================================================
# 1. PDF Processing
# =============================================================================

def extract_text_from_pdf(pdf_path: str) -> str:
    """Extract text from PDF using pdfplumber."""
    import pdfplumber
    
    text_content = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text_content.append(page.extract_text() or "")
    
    return "\n\n".join(text_content)


def extract_tables_from_pdf(pdf_path: str) -> list[pd.DataFrame]:
    """Extract tables from PDF using pdfplumber."""
    import pdfplumber
    
    tables = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_tables = page.extract_tables()
            for table in page_tables:
                if table:
                    df = pd.DataFrame(table[1:], columns=table[0])
                    tables.append(df)
    
    return tables


def extract_tables_with_tabula(pdf_path: str) -> list[pd.DataFrame]:
    """Extract tables from PDF using tabula-py (requires Java)."""
    import tabula
    
    tables = tabula.read_pdf(pdf_path, pages='all')
    return tables


def pdf_to_images(pdf_path: str, output_dir: str = "pdf_images") -> list[str]:
    """Convert PDF pages to images."""
    from pdf2image import convert_from_path
    
    Path(output_dir).mkdir(exist_ok=True)
    images = convert_from_path(pdf_path)
    
    image_paths = []
    for i, image in enumerate(images):
        path = f"{output_dir}/page_{i+1}.png"
        image.save(path)
        image_paths.append(path)
    
    return image_paths


def extract_text_with_pymupdf(pdf_path: str) -> str:
    """Fast PDF text extraction with PyMuPDF."""
    import fitz  # pymupdf
    
    doc = fitz.open(pdf_path)
    text_content = []
    
    for page in doc:
        text_content.append(page.get_text())
    
    doc.close()
    return "\n\n".join(text_content)


# =============================================================================
# 2. Excel Processing
# =============================================================================

def read_excel(excel_path: str, sheet_name: str = None) -> pd.DataFrame:
    """Read Excel file into DataFrame."""
    return pd.read_excel(excel_path, sheet_name=sheet_name)


def read_all_sheets(excel_path: str) -> dict[str, pd.DataFrame]:
    """Read all sheets from Excel file."""
    return pd.read_excel(excel_path, sheet_name=None)


def write_excel(df: pd.DataFrame, output_path: str, sheet_name: str = "Sheet1"):
    """Write DataFrame to Excel file."""
    df.to_excel(output_path, sheet_name=sheet_name, index=False)


def write_multiple_sheets(dataframes: dict[str, pd.DataFrame], output_path: str):
    """Write multiple DataFrames to different sheets."""
    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        for sheet_name, df in dataframes.items():
            df.to_excel(writer, sheet_name=sheet_name, index=False)


# =============================================================================
# 3. Word Document Processing
# =============================================================================

def read_word_document(docx_path: str) -> dict:
    """Extract content from Word document."""
    from docx import Document
    
    doc = Document(docx_path)
    
    paragraphs = [para.text for para in doc.paragraphs if para.text.strip()]
    
    tables = []
    for table in doc.tables:
        table_data = []
        for row in table.rows:
            row_data = [cell.text for cell in row.cells]
            table_data.append(row_data)
        if table_data:
            tables.append(pd.DataFrame(table_data[1:], columns=table_data[0]))
    
    return {
        'paragraphs': paragraphs,
        'tables': tables
    }


def word_to_markdown(docx_path: str) -> str:
    """Convert Word document to Markdown."""
    import mammoth
    
    with open(docx_path, "rb") as docx_file:
        result = mammoth.convert_to_markdown(docx_file)
        return result.value


def word_to_html(docx_path: str) -> str:
    """Convert Word document to HTML."""
    import mammoth
    
    with open(docx_path, "rb") as docx_file:
        result = mammoth.convert_to_html(docx_file)
        return result.value


# =============================================================================
# 4. PowerPoint Processing
# =============================================================================

def read_powerpoint(pptx_path: str) -> list[dict]:
    """Extract content from PowerPoint presentation."""
    from pptx import Presentation
    
    prs = Presentation(pptx_path)
    slides_content = []
    
    for slide_num, slide in enumerate(prs.slides, 1):
        slide_text = []
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                slide_text.append(shape.text)
        
        slides_content.append({
            'slide_number': slide_num,
            'text': "\n".join(slide_text)
        })
    
    return slides_content


# =============================================================================
# 5. CSV Processing
# =============================================================================

def read_csv(csv_path: str, **kwargs) -> pd.DataFrame:
    """Read CSV file into DataFrame."""
    return pd.read_csv(csv_path, **kwargs)


def write_csv(df: pd.DataFrame, output_path: str, **kwargs):
    """Write DataFrame to CSV file."""
    df.to_csv(output_path, index=False, **kwargs)


# =============================================================================
# 6. Universal Document Loader (unstructured)
# =============================================================================

def load_any_document(file_path: str) -> list:
    """Load any document type using unstructured."""
    from unstructured.partition.auto import partition
    
    elements = partition(filename=file_path)
    return [str(el) for el in elements]


# =============================================================================
# Example Usage
# =============================================================================

if __name__ == "__main__":
    print("Document processing tools ready!")
    print("\nAvailable functions:")
    print("  - extract_text_from_pdf(pdf_path)")
    print("  - extract_tables_from_pdf(pdf_path)")
    print("  - pdf_to_images(pdf_path)")
    print("  - read_excel(excel_path)")
    print("  - read_word_document(docx_path)")
    print("  - read_powerpoint(pptx_path)")
    print("  - load_any_document(file_path)")
    print("\n✅ Ready to process documents!")
