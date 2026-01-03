# Research Toolkit 🔬

A comprehensive Python toolkit for web scraping, document processing, image understanding, and AI integration. Everything you need for research and data extraction in one repository.

---

## 🚀 Capabilities

| Category              | What You Can Do                                                            |
| --------------------- | -------------------------------------------------------------------------- |
| 🌐 **Web Scraping**   | Scrape websites, handle JavaScript pages, extract articles, build crawlers |
| 📄 **PDF Processing** | Extract text, tables, convert to images, OCR scanned documents             |
| 📊 **Excel/CSV**      | Read, write, analyze spreadsheets with pandas                              |
| 📝 **Documents**      | Process Word (.docx), PowerPoint (.pptx), convert to Markdown              |
| 🖼️ **Images**         | Process images, OCR text extraction, AI-powered analysis                   |
| 🤖 **AI Integration** | OpenAI GPT-4, Claude, LangChain, Hugging Face models                       |

---

## ⚡ Quick Start

### 1. Clone & Setup

```bash
git clone https://github.com/YOUR_USERNAME/research-toolkit.git
cd research-toolkit
./setup.sh
```

### 2. Activate Environment

```bash
source .venv/bin/activate
```

### 3. Set API Keys (for AI features)

```bash
export OPENAI_API_KEY="your-key"
export ANTHROPIC_API_KEY="your-key"
```

---

## 📦 What's Included

### Python Packages (50+)

<details>
<summary><b>Web Scraping & HTTP</b></summary>

- `requests` - Simple HTTP requests
- `beautifulsoup4` + `lxml` - HTML/XML parsing
- `httpx` - Modern async HTTP client
- `aiohttp` - Async HTTP client/server
- `playwright` - Browser automation (JS rendering)
- `selenium` - Browser automation
- `scrapy` - Web scraping framework
- `trafilatura` - Article extraction
- `newspaper3k` - News article extraction
- `readability-lxml` - Content extraction
</details>

<details>
<summary><b>PDF Processing</b></summary>

- `pdfplumber` - PDF text/table extraction
- `PyPDF2` / `pypdf` - PDF manipulation
- `pymupdf` (fitz) - Fast PDF processing
- `pdf2image` - PDF to image conversion
- `tabula-py` - PDF table extraction (requires Java)
- `camelot-py` - PDF table extraction
</details>

<details>
<summary><b>Excel & Documents</b></summary>

- `pandas` - Data manipulation & analysis
- `openpyxl` - Excel read/write (.xlsx)
- `xlrd` - Excel read (.xls)
- `xlsxwriter` - Excel writing
- `python-docx` - Word documents
- `python-pptx` - PowerPoint files
- `mammoth` - Word to Markdown/HTML
- `unstructured` - Universal document loader
- `markdownify` - HTML to Markdown
- `html2text` - HTML to plain text
</details>

<details>
<summary><b>Image & OCR</b></summary>

- `pillow` (PIL) - Image processing
- `opencv-python` - Computer vision
- `pytesseract` - OCR (requires Tesseract)
- `easyocr` - Deep learning OCR
</details>

<details>
<summary><b>AI & Machine Learning</b></summary>

- `openai` - GPT-4, embeddings, vision
- `anthropic` - Claude API
- `langchain` - LLM application framework
- `langchain-community` - Community integrations
- `langchain-openai` - OpenAI for LangChain
- `transformers` - Hugging Face models
- `torch` + `torchvision` - PyTorch
- `tiktoken` - Token counting
</details>

### VS Code Extensions

| Extension     | Purpose                     |
| ------------- | --------------------------- |
| Excel Viewer  | View/edit Excel & CSV files |
| PDF Viewer    | View PDF documents          |
| REST Client   | Test APIs in VS Code        |
| Data Preview  | Preview JSON, CSV, Parquet  |
| SQLite Viewer | Browse SQLite databases     |
| Image Preview | Preview images in editor    |

### System Dependencies

| Tool      | Purpose                        |
| --------- | ------------------------------ |
| Tesseract | OCR engine for text extraction |
| OpenJDK   | Java runtime for tabula-py     |
| Poppler   | PDF rendering for pdf2image    |

---

## 📁 Repository Structure

```
research-toolkit/
├── README.md              # This file
├── Repo-Build.md          # Build instructions & prompts
├── requirements.txt       # Python dependencies
├── setup.sh               # One-command setup
├── .vscode/
│   └── extensions.json    # Recommended extensions
├── examples/
│   ├── web_scraping_examples.py
│   ├── document_processing_examples.py
│   ├── image_processing_examples.py
│   └── ai_integration_examples.py
└── templates/
    └── .env.example       # Environment template
```

---

## 📚 Usage Examples

### Scrape a Website

```python
import requests
from bs4 import BeautifulSoup

response = requests.get("https://example.com")
soup = BeautifulSoup(response.text, 'lxml')
print(soup.title.string)
```

### Extract Text from PDF

```python
import pdfplumber

with pdfplumber.open("document.pdf") as pdf:
    for page in pdf.pages:
        print(page.extract_text())
```

### Read Excel File

```python
import pandas as pd

df = pd.read_excel("spreadsheet.xlsx")
print(df.head())
```

### OCR an Image

```python
from PIL import Image
import pytesseract

text = pytesseract.image_to_string(Image.open("image.png"))
print(text)
```

### Chat with AI

```python
from openai import OpenAI

client = OpenAI()
response = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "Hello!"}]
)
print(response.choices[0].message.content)
```

### Analyze Image with AI

```python
from openai import OpenAI
import base64

client = OpenAI()
with open("image.png", "rb") as f:
    image_data = base64.b64encode(f.read()).decode()

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[{
        "role": "user",
        "content": [
            {"type": "text", "text": "Describe this image"},
            {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{image_data}"}}
        ]
    }]
)
print(response.choices[0].message.content)
```

---

## 🔧 Detailed Documentation

See the [examples/](examples/) folder for comprehensive code examples:

- **Web Scraping**: Basic requests, async scraping, Playwright, Scrapy
- **Documents**: PDF, Word, Excel, PowerPoint processing
- **Images**: PIL, OpenCV, OCR with Tesseract and EasyOCR
- **AI**: OpenAI, Claude, LangChain document Q&A

---

## ⚠️ Troubleshooting

### Tesseract Not Found

```bash
brew install tesseract
```

### Java Not Found (for tabula-py)

```bash
brew install openjdk
echo 'export PATH="/opt/homebrew/opt/openjdk/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

### Playwright Browsers Not Installed

```bash
playwright install
```

---

## 📄 License

MIT License - Free for personal and commercial use.

---

_Built with ❤️ for researchers and developers_
