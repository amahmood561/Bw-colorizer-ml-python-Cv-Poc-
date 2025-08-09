from fastapi.testclient import TestClient
from pathlib import Path
from app.main import app

client = TestClient(app)
ASSET = Path(__file__).parent / "assets" / "grayscale_sample.png"


def test_root():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_colorize_png_roundtrip():
    if not ASSET.exists():
        # Basic smoke; asset included in repo but guard anyway
        return
    with ASSET.open("rb") as f:
        r = client.post("/colorize", files={"file": ("gray.png", f, "image/png")})
    assert r.status_code == 200
    assert r.headers.get("content-type") == "image/png"
    assert len(r.content) > 1000
