"""
Image Processing & Understanding Examples
==========================================
Examples for image processing, OCR, and AI-powered image understanding.
"""

from pathlib import Path
from PIL import Image
import numpy as np

# =============================================================================
# 1. Basic Image Operations with Pillow
# =============================================================================

def load_image(image_path: str) -> Image.Image:
    """Load an image file."""
    return Image.open(image_path)


def resize_image(image: Image.Image, width: int, height: int) -> Image.Image:
    """Resize image to specified dimensions."""
    return image.resize((width, height))


def convert_image_format(input_path: str, output_path: str):
    """Convert image to different format."""
    img = Image.open(input_path)
    img.save(output_path)


def get_image_info(image_path: str) -> dict:
    """Get image metadata."""
    img = Image.open(image_path)
    return {
        'format': img.format,
        'mode': img.mode,
        'size': img.size,
        'width': img.width,
        'height': img.height
    }


# =============================================================================
# 2. Image Processing with OpenCV
# =============================================================================

def load_image_cv(image_path: str):
    """Load image with OpenCV."""
    import cv2
    return cv2.imread(image_path)


def convert_to_grayscale(image_path: str, output_path: str):
    """Convert image to grayscale."""
    import cv2
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cv2.imwrite(output_path, gray)
    return gray


def detect_edges(image_path: str, output_path: str):
    """Detect edges in image using Canny."""
    import cv2
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    edges = cv2.Canny(img, 100, 200)
    cv2.imwrite(output_path, edges)
    return edges


def resize_image_cv(image_path: str, scale_percent: int = 50) -> np.ndarray:
    """Resize image by percentage."""
    import cv2
    img = cv2.imread(image_path)
    width = int(img.shape[1] * scale_percent / 100)
    height = int(img.shape[0] * scale_percent / 100)
    return cv2.resize(img, (width, height))


# =============================================================================
# 3. OCR with Tesseract
# =============================================================================

def ocr_image_tesseract(image_path: str) -> str:
    """Extract text from image using Tesseract OCR.
    
    Requires Tesseract to be installed:
    brew install tesseract
    """
    import pytesseract
    
    img = Image.open(image_path)
    text = pytesseract.image_to_string(img)
    return text


def ocr_with_boxes(image_path: str) -> dict:
    """Extract text with bounding box information."""
    import pytesseract
    
    img = Image.open(image_path)
    data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)
    return data


# =============================================================================
# 4. OCR with EasyOCR (Deep Learning)
# =============================================================================

def ocr_image_easyocr(image_path: str, languages: list = ['en']) -> list:
    """Extract text from image using EasyOCR (deep learning).
    
    Supports multiple languages: ['en'], ['en', 'fr'], ['ch_sim', 'en'], etc.
    """
    import easyocr
    
    reader = easyocr.Reader(languages)
    results = reader.readtext(image_path)
    
    # results is list of (bbox, text, confidence)
    return [
        {
            'text': text,
            'confidence': conf,
            'bbox': bbox
        }
        for bbox, text, conf in results
    ]


# =============================================================================
# 5. Image Understanding with AI (OpenAI Vision)
# =============================================================================

def analyze_image_openai(image_path: str, prompt: str = "Describe this image in detail") -> str:
    """Analyze image using OpenAI's Vision API.
    
    Requires OPENAI_API_KEY environment variable.
    """
    import base64
    from openai import OpenAI
    
    client = OpenAI()
    
    # Encode image to base64
    with open(image_path, "rb") as image_file:
        base64_image = base64.b64encode(image_file.read()).decode('utf-8')
    
    # Determine image type
    suffix = Path(image_path).suffix.lower()
    media_type = {
        '.jpg': 'image/jpeg',
        '.jpeg': 'image/jpeg',
        '.png': 'image/png',
        '.gif': 'image/gif',
        '.webp': 'image/webp'
    }.get(suffix, 'image/jpeg')
    
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:{media_type};base64,{base64_image}"
                        }
                    }
                ]
            }
        ],
        max_tokens=1000
    )
    
    return response.choices[0].message.content


# =============================================================================
# 6. Image Understanding with Anthropic Claude
# =============================================================================

def analyze_image_claude(image_path: str, prompt: str = "Describe this image in detail") -> str:
    """Analyze image using Anthropic's Claude API.
    
    Requires ANTHROPIC_API_KEY environment variable.
    """
    import base64
    import anthropic
    
    client = anthropic.Anthropic()
    
    # Encode image to base64
    with open(image_path, "rb") as image_file:
        base64_image = base64.b64encode(image_file.read()).decode('utf-8')
    
    # Determine image type
    suffix = Path(image_path).suffix.lower()
    media_type = {
        '.jpg': 'image/jpeg',
        '.jpeg': 'image/jpeg',
        '.png': 'image/png',
        '.gif': 'image/gif',
        '.webp': 'image/webp'
    }.get(suffix, 'image/jpeg')
    
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1000,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "image",
                        "source": {
                            "type": "base64",
                            "media_type": media_type,
                            "data": base64_image
                        }
                    },
                    {
                        "type": "text",
                        "text": prompt
                    }
                ]
            }
        ]
    )
    
    return response.content[0].text


# =============================================================================
# Example Usage
# =============================================================================

if __name__ == "__main__":
    print("Image processing tools ready!")
    print("\nAvailable functions:")
    print("  - load_image(image_path)")
    print("  - resize_image(image, width, height)")
    print("  - get_image_info(image_path)")
    print("  - convert_to_grayscale(image_path, output_path)")
    print("  - detect_edges(image_path, output_path)")
    print("  - ocr_image_tesseract(image_path)")
    print("  - ocr_image_easyocr(image_path)")
    print("  - analyze_image_openai(image_path, prompt)")
    print("  - analyze_image_claude(image_path, prompt)")
    print("\n✅ Ready to process images!")
