# Black & White → Color (OpenCV + FastAPI)

A compact, production-minded POC that colorizes grayscale images using the
**Zhang et al. (ECCV 2016)** model via OpenCV’s DNN module. Ships with a web API (FastAPI),
GitHub Actions CI, tests, and Docker.

### 🚀 Quickstart
```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 1) Download model files (one-time)
python -m src.models --download

# 2) Run API
uvicorn app.main:app --reload --port 8000

# 3) cURL an image
curl -X POST http://localhost:8000/colorize \
  -F "file=@tests/assets/grayscale_sample.png" \
  -o colorized.png  # server returns the colorized PNG

# 4) Tests
pytest -q
```

### 🧠 Model

- **Paper**: Colorful Image Colorization (ECCV’16) – Richard Zhang et al.
- **Files (downloaded automatically)**
  - `colorization_deploy_v2.prototxt`
  - `colorization_release_v2.caffemodel`
  - `pts_in_hull.npy`

> We reference the download URLs cited in OpenCV’s sample docs.

### ✨ Features

- Pure-Python, CPU-friendly inference (no GPU required)
- FastAPI endpoint: `POST /colorize` (multipart image upload)
- Returns a **PNG** image (content-type `image/png`)
- Deterministic, stateless API
- Minimal, readable code; easy to extend

### 🧪 Testing

- API smoke tests using `httpx` + FastAPI TestClient
- Includes a small grayscale sample image

### 🐳 Docker

```bash
docker build -t bw-colorizer .
docker run -p 8000:8000 bw-colorizer
```

### 🔧 Extend

- Add /batch endpoint (multiple files in one call)
- Add simple React dropzone UI
- Save before/after to `outputs/` for gallery
