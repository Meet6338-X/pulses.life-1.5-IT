from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from transformers import pipeline
from PIL import Image
import io
import torch
import logging
import os
from loguru import logger
from dotenv import load_dotenv

load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger.add(os.getenv("LOG_FILE", "medgamma.log"), rotation="10 MB", retention="1 week")

app = FastAPI(title="Pulses Life Chat API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load pipeline
MODEL_NAME = os.getenv("MODEL_NAME", "google/medgemma-1.5-4b-it")
pipe = pipeline(
    "image-text-to-text",
    model=MODEL_NAME,
    dtype=torch.bfloat16,
    device_map="auto",
)


@app.post("/chat")
async def chat(text: str = Form(...), image: UploadFile = File(None)):
    try:
        logger.info(
            f"Received chat request: text='{text[:50]}...', image={image.filename if image else None}"
        )

        # Validate text
        if not text.strip():
            raise HTTPException(status_code=400, detail="Text input cannot be empty")
        if len(text) > 1000:
            raise HTTPException(
                status_code=400, detail="Text input too long (max 1000 characters)"
            )

        # Validate image
        if image:
            if image.size > 10 * 1024 * 1024:  # 10MB
                raise HTTPException(
                    status_code=400, detail="Image file too large (max 10MB)"
                )
            if not image.content_type.startswith("image/"):
                raise HTTPException(status_code=400, detail="Invalid image file type")

        content = [{"type": "text", "text": text}]

        if image:
            # Read image
            image_data = await image.read()
            try:
                img = Image.open(io.BytesIO(image_data))
                img.verify()  # Verify it's a valid image
                img = Image.open(io.BytesIO(image_data))  # Re-open after verify
            except Exception as e:
                logger.error(f"Invalid image: {e}")
                raise HTTPException(status_code=400, detail="Invalid image file")
            content.append({"type": "image", "image": img})

        messages = [
            {
                "role": "system",
                "content": [
                    {"type": "text", "text": "You are a helpful medical AI assistant."}
                ],
            },
            {"role": "user", "content": content},
        ]

        logger.info("Generating response...")
        response = pipe(text=messages, max_new_tokens=128)

        generated_text = response[0]["generated_text"][-1]["content"]
        # Clean special tokens
        import re

        generated_text = re.sub(r"<[^>]+>", "", generated_text).strip()
        logger.info(f"Generated response: '{generated_text[:50]}...'")

        return {"response": generated_text}

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in chat: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


@app.get("/health")
async def health_check():
    return {"status": "healthy", "model": "medgemma-1.5-4b-it"}


if __name__ == "__main__":
    import uvicorn

    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8000))

    uvicorn.run(app, host=host, port=port)
