# Repo-Build.md - Research Toolkit Repository

## 📋 Prompt Used to update This Repository

### Original Prompt

> "I want this repository to have all the resources and tools like web scraping, reading all the websites, understanding images, understanding PDFs, understanding Excel and other documents. Can you please make sure we install all the things that we need in terms of extensions or any other tools that we need?"

### Improved Prompt (Recommended)

> **Create a comprehensive Python research toolkit repository with the following capabilities:**
>
> **1. Web Scraping & Content Extraction:**
>
> - Basic HTTP requests with `requests` and `BeautifulSoup`
> - Async scraping with `httpx` and `aiohttp`
> - JavaScript-rendered pages with `Playwright` and `Selenium`
> - Clean article extraction with `trafilatura` and `newspaper3k`
> - Full web crawling with `Scrapy`
>
> **2. Document Processing:**
>
> - PDF: text/table extraction, PDF-to-image conversion, OCR on scanned PDFs
> - Excel: read/write .xlsx and .xls files, CSV/TSV processing
> - Word: .docx reading and conversion to Markdown/HTML
> - PowerPoint: .pptx reading
> - Universal document loading
>
> **3. Image Understanding:**
>
> - Image manipulation with `Pillow` and `OpenCV`
> - OCR with `Tesseract` and `EasyOCR`
> - AI-powered image analysis via OpenAI Vision and Claude
>
> **4. AI & LLM Integration:**
>
> - OpenAI GPT-4 for chat, analysis, embeddings
> - Anthropic Claude for reasoning and vision
> - LangChain for document Q&A pipelines
> - Hugging Face Transformers for local models
>
> **5. Setup Requirements:**
>
> - VS Code extensions for viewing PDFs, Excel, images, REST APIs
> - Python virtual environment with all packages
> - System dependencies: Tesseract, Java (OpenJDK), Poppler
> - Setup script for one-command installation
>
> **Include example scripts demonstrating each capability.**

---

## 🏗️ Repository Structure

```
research-toolkit/
├── README.md                    # Main documentation
├── Repo-Build.md               # This file - build instructions
├── requirements.txt            # Python dependencies
├── setup.sh                    # One-command setup script
├── .vscode/
│   └── extensions.json         # Recommended VS Code extensions
├── examples/
│   ├── web_scraping_examples.py       # Web scraping demos
│   ├── document_processing_examples.py # PDF, Word, Excel
│   ├── image_processing_examples.py   # Image & OCR
│   └── ai_integration_examples.py     # OpenAI, Claude, LangChain
├── templates/
│   └── .env.example            # Environment variables template
└── docs/
    ├── WEB_SCRAPING.md         # Web scraping guide
    ├── DOCUMENTS.md            # Document processing guide
    ├── IMAGES.md               # Image processing guide
    └── AI_INTEGRATION.md       # AI/LLM usage guide
```

---

## 📦 Required Components

### Python Packages (50+)

| Category               | Packages                                                                                                                                       |
| ---------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| **Web Scraping**       | `requests`, `beautifulsoup4`, `lxml`, `httpx`, `aiohttp`, `playwright`, `selenium`, `scrapy`, `trafilatura`, `newspaper3k`, `readability-lxml` |
| **PDF Processing**     | `PyPDF2`, `pypdf`, `pdfplumber`, `pdf2image`, `pymupdf`, `tabula-py`, `camelot-py`                                                             |
| **Excel/Spreadsheets** | `openpyxl`, `xlrd`, `pandas`, `xlsxwriter`                                                                                                     |
| **Documents**          | `python-docx`, `python-pptx`, `mammoth`, `unstructured`, `markdownify`, `html2text`                                                            |
| **Image/OCR**          | `pillow`, `opencv-python`, `pytesseract`, `easyocr`                                                                                            |
| **AI/ML**              | `openai`, `anthropic`, `transformers`, `torch`, `torchvision`, `langchain`, `langchain-community`, `langchain-openai`, `tiktoken`              |
| **Utilities**          | `pydantic`, `tqdm`, `rich`, `pytest`, `ipykernel`, `jupyter`                                                                                   |

### VS Code Extensions

| Extension ID                            | Purpose                           |
| --------------------------------------- | --------------------------------- |
| `GrapeCity.gc-excelviewer`              | Excel/CSV viewer                  |
| `tomoki1207.pdf`                        | PDF viewer                        |
| `qwtel.sqlite-viewer`                   | SQLite database viewer            |
| `kisstkondoros.vscode-gutter-preview`   | Image preview in gutter           |
| `humao.rest-client`                     | REST API testing                  |
| `RandomFractalsInc.vscode-data-preview` | Data preview (JSON, CSV, Parquet) |
| `ms-toolsai.datawrangler`               | Data analysis with pandas         |

### System Dependencies (macOS via Homebrew)

| Tool          | Install Command          | Purpose            |
| ------------- | ------------------------ | ------------------ |
| **Tesseract** | `brew install tesseract` | OCR engine         |
| **OpenJDK**   | `brew install openjdk`   | Java for tabula-py |
| **Poppler**   | `brew install poppler`   | PDF rendering      |

---

## 🚀 Build Steps

### Step 1: Create Repository

```bash
mkdir research-toolkit && cd research-toolkit
git init
```

### Step 2: Create Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Python Packages

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Install Playwright Browsers

```bash
playwright install
```

### Step 5: Install System Dependencies (macOS)

```bash
brew install tesseract openjdk poppler
```

### Step 6: Configure Java Path

```bash
echo 'export PATH="/opt/homebrew/opt/openjdk/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

### Step 7: Set Up API Keys

```bash
export OPENAI_API_KEY="your-openai-key"
export ANTHROPIC_API_KEY="your-anthropic-key"
```

---

## ✅ Verification Checklist

Run these commands to verify setup:

```bash
# Python environment
python --version  # Should be 3.11+

# Web scraping
python -c "import requests, bs4, httpx, playwright; print('✅ Web scraping ready')"

# PDF processing
python -c "import pdfplumber, PyPDF2, pdf2image; print('✅ PDF processing ready')"

# Excel/Documents
python -c "import pandas, openpyxl, docx; print('✅ Documents ready')"

# Image/OCR
python -c "import PIL, cv2, pytesseract; print('✅ Image/OCR ready')"

# AI/ML
python -c "import openai, anthropic, langchain; print('✅ AI ready')"

# Tesseract
tesseract --version

# Java
java --version

# Poppler
pdftoppm -v
```

---

## 📝 Usage Examples

### Quick Start

```python
# Activate environment first
# source .venv/bin/activate

# Scrape a website
from examples.web_scraping_examples import scrape_with_requests
result = scrape_with_requests("https://example.com")

# Extract text from PDF
from examples.document_processing_examples import extract_text_from_pdf
text = extract_text_from_pdf("document.pdf")

# OCR an image
from examples.image_processing_examples import ocr_image_tesseract
text = ocr_image_tesseract("screenshot.png")

# Chat with AI
from examples.ai_integration_examples import chat_with_openai
response = chat_with_openai("Summarize this text...")
```

---

## 🔄 Maintenance

### Update All Packages

```bash
pip install --upgrade -r requirements.txt
```

### Update Playwright Browsers

```bash
playwright install
```

### Check for Outdated Packages

```bash
pip list --outdated
```

---

## 📄 License

MIT License - Free for personal and commercial use.

---

_Created with GitHub Copilot assistance_
