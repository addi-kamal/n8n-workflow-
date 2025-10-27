import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__))) 

import io
import pytest
from fastapi.testclient import TestClient
from PIL import Image, ImageDraw
from ocr_api.ocr_api import app

client = TestClient(app)

@pytest.fixture
def simple_image_bytes():
    """Créer une image contenant du texte 'Bonjour OCR'."""
    img = Image.new("RGB", (300, 100), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    d.text((10, 40), "Bonjour OCR", fill=(0, 0, 0))
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return buf.getvalue()


def test_ocr_image(simple_image_bytes):
    """Tester l'extraction de texte sur une image"""
    response = client.post(
        "/ocr",
        files={"file": ("test.png", simple_image_bytes, "image/png")}
    )

    assert response.status_code == 200
    data = response.json()
    assert "filename" in data
    assert "text" in data
    print("Texte OCR extrait :", data["text"])

    assert "Hello" in data["text"] or "OCR" in data["text"]
