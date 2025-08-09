from __future__ import annotations
from pathlib import Path
import numpy as np
import cv2
from .models import PROTOTXT, CAFFEMODEL, PTS_IN_HULL, ensure_models

# Model constants from OpenCV’s sample implementation
INPUT_WIDTH = 224
INPUT_HEIGHT = 224


def _load_net():
    ensure_models()
    net = cv2.dnn.readNetFromCaffe(str(PROTOTXT), str(CAFFEMODEL))

    pts = np.load(str(PTS_IN_HULL))  # (313, 2)
    class8 = net.getLayerId("class8_ab")
    conv8 = net.getLayerId("conv8_313_rh")
    pts = pts.transpose().reshape(2, 313, 1, 1)
    net.getLayer(class8).blobs = [pts.astype("float32")]
    net.getLayer(conv8).blobs = [np.full([1, 313], 2.606, dtype="float32")]
    return net


def colorize_bgr(gray_bgr: np.ndarray) -> np.ndarray:
    """Colorize a grayscale BGR image and return a BGR color image."""
    if gray_bgr.ndim == 2 or gray_bgr.shape[2] == 1:
        gray_bgr = cv2.cvtColor(gray_bgr, cv2.COLOR_GRAY2BGR)

    h, w = gray_bgr.shape[:2]

    # Convert to Lab
    lab = cv2.cvtColor(gray_bgr, cv2.COLOR_BGR2LAB)
    L = lab[:, :, 0]
    L_rs = cv2.resize(L, (INPUT_WIDTH, INPUT_HEIGHT))
    L_rs = L_rs.astype("float32") / 255.0 * 100.0  # [0,100]

    net = _load_net()
    blob = cv2.dnn.blobFromImage(L_rs)
    net.setInput(blob)
    ab = net.forward(["class8_ab", "conv8_313_rh"])  # ensure forward pass
    ab = net.forward()[0, :, :, :].transpose((1, 2, 0))  # (56,56,2)

    ab = cv2.resize(ab, (w, h))
    L = L.astype("float32")
    Lab_out = np.concatenate((L[..., None], ab), axis=2)
    bgr_out = cv2.cvtColor(Lab_out, cv2.COLOR_Lab2BGR)
    bgr_out = np.clip(bgr_out, 0, 255).astype("uint8")
    return bgr_out
