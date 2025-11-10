# backend/ai_service.py
import requests
import json

API_URL = "https://api-inference.huggingface.co/models/google/vit-base-patch16-224"
HEADERS = {"Authorization": f"Bearer YOUR_HUGGINGFACE_API_KEY"}  # replace with your key

def classify_image(file):
    response = requests.post(API_URL, headers=HEADERS, files={"file": file})
    result = response.json()

    try:
        label = result[0]["label"].lower()
    except (KeyError, IndexError, TypeError):
        label = "other"

    # Simplify to civic categories
    if "road" in label or "pothole" in label:
        return "road"
    elif "garbage" in label or "trash" in label:
        return "garbage"
    elif "light" in label:
        return "streetlight"
    elif "water" in label or "pipe" in label:
        return "water"
    else:
        return "other"
