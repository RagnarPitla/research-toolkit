#!/bin/bash
# ============================================================================
# Research Toolkit Setup Script
# Run this script to set up everything you need
# ============================================================================

set -e  # Exit on error

echo "🚀 Setting up Research Toolkit..."
echo ""

# Check Python version
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.11+ first."
    exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
echo "📍 Found Python $PYTHON_VERSION"

# Create virtual environment
if [ ! -d ".venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv .venv
else
    echo "✅ Virtual environment already exists"
fi

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip
echo "📥 Upgrading pip..."
pip install --upgrade pip --quiet

# Install Python packages
echo "📥 Installing Python packages (this may take a few minutes)..."
pip install -r requirements.txt --quiet

# Install Playwright browsers
echo "🌐 Installing Playwright browsers..."
playwright install chromium --quiet 2>/dev/null || playwright install

# macOS-specific setup
if [[ "$OSTYPE" == "darwin"* ]]; then
    if command -v brew &> /dev/null; then
        echo "🍺 Checking system dependencies..."
        
        # Tesseract OCR
        if ! command -v tesseract &> /dev/null; then
            echo "  📥 Installing Tesseract OCR..."
            brew install tesseract --quiet
        else
            echo "  ✅ Tesseract already installed"
        fi
        
        # OpenJDK (for tabula-py)
        if ! brew list openjdk &> /dev/null 2>&1; then
            echo "  📥 Installing OpenJDK..."
            brew install openjdk --quiet
            echo 'export PATH="/opt/homebrew/opt/openjdk/bin:$PATH"' >> ~/.zshrc
        else
            echo "  ✅ OpenJDK already installed"
        fi
        
        # Poppler (for pdf2image)
        if ! command -v pdftoppm &> /dev/null; then
            echo "  📥 Installing Poppler..."
            brew install poppler --quiet
        else
            echo "  ✅ Poppler already installed"
        fi
    else
        echo ""
        echo "⚠️  Homebrew not found. Install system dependencies manually:"
        echo "    brew install tesseract openjdk poppler"
    fi
fi

# Create .env file if it doesn't exist
if [ ! -f ".env" ] && [ -f "templates/.env.example" ]; then
    cp templates/.env.example .env
    echo "📝 Created .env file from template"
fi

echo ""
echo "============================================"
echo "✅ Setup Complete!"
echo "============================================"
echo ""
echo "📋 Next steps:"
echo ""
echo "  1. Activate the environment:"
echo "     source .venv/bin/activate"
echo ""
echo "  2. Set your API keys (for AI features):"
echo "     export OPENAI_API_KEY='your-key'"
echo "     export ANTHROPIC_API_KEY='your-key'"
echo ""
echo "  3. Run example scripts:"
echo "     python examples/web_scraping_examples.py"
echo ""
echo "============================================"
