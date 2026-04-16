from huggingface_hub import login
from transformers import AutoProcessor, AutoModelForImageTextToText

# Authenticate with Hugging Face
login("huggingface_token")

# This will download and cache the model if not already present
processor = AutoProcessor.from_pretrained("google/medgemma-1.5-4b-it")
model = AutoModelForImageTextToText.from_pretrained("google/medgemma-1.5-4b-it")

print("Model and processor downloaded and cached.")
