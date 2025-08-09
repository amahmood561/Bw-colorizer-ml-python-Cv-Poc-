from __future__ import annotations
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import Response
import numpy as np
import cv2
from PIL import Image
from io import BytesIO

from src.colorize import colorize_bgr

app = FastAPI(title="BW→Color API", version="1.0.0")


@app.get("/")
def root():
    return {"status": "ok", "hint": "POST /colorize with multipart image file"}


@app.post("/colorize")
async def colorize(file: UploadFile = File(...)):
    try:
        content = await file.read()
        image = Image.open(BytesIO(content)).convert("L")  # grayscale strictly
        bgr = cv2.cvtColor(np.array(image), cv2.COLOR_GRAY2BGR)
        colorized = colorize_bgr(bgr)

        # Encode as PNG to return directly
        ok, buf = cv2.imencode(".png", colorized)
        if not ok:
            raise RuntimeError("PNG encoding failed")
        return Response(content=buf.tobytes(), media_type="image/png")
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Colorization failed: {e}")
