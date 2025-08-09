from __future__ import annotations
from pathlib import Path
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
MODELS_DIR = ROOT / "models"
MODELS_DIR.mkdir(parents=True, exist_ok=True)

PROTOTXT = MODELS_DIR / "colorization_deploy_v2.prototxt"
CAFFEMODEL = MODELS_DIR / "colorization_release_v2.caffemodel"
PTS_IN_HULL = MODELS_DIR / "pts_in_hull.npy"

# URLs referenced by OpenCV sample docs / author repos
URLS = {
    PROTOTXT: "https://raw.githubusercontent.com/richzhang/colorization/caffe/colorization/models/colorization_deploy_v2.prototxt",
    CAFFEMODEL: "http://eecs.berkeley.edu/~rich.zhang/projects/2016_colorization/files/demo_v2/colorization_release_v2.caffemodel",
    PTS_IN_HULL: "https://raw.githubusercontent.com/richzhang/colorization/caffe/colorization/resources/pts_in_hull.npy",
}


def ensure_models() -> None:
    for path, url in URLS.items():
        if not path.exists():
            print(f"[download] {path.name} → {url}")
            urllib.request.urlretrieve(url, path)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--download", action="store_true")
    args = parser.parse_args()
    if args.download:
        ensure_models()
        print("✓ Model files ready in", MODELS_DIR)
