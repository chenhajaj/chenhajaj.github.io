"""Daylight versions of the dark research illustrations.

Turns light lines on a dark ground into coloured lines on a light one: the
lightness is flipped in Lab space and the hues are kept. Photo panels inside a
picture stay as they are; a scene with people is only brightened, never flipped.
Run from the repository root: python3 scripts/day-illustrations/make.py
"""
import cv2
import numpy as np

IMG = "assets/img/"
# Corners of the three photos in tourism-new.png (1376x768).
PHOTOS = [
    [(53, 56), (380, 106), (380, 310), (53, 289)],
    [(53, 344), (379, 358), (379, 544), (53, 559)],
    [(53, 617), (379, 595), (379, 796), (53, 834)],
]


def lab(name):
    im = cv2.imread(IMG + name, cv2.IMREAD_COLOR)
    return im, cv2.cvtColor((im / 255).astype("f4"), cv2.COLOR_BGR2LAB)


def save(name, out):
    rgb = cv2.cvtColor(out.astype("f4"), cv2.COLOR_LAB2BGR)
    out = np.clip(rgb * 255, 0, 255).astype("uint8")
    return out


def flip(name, ground):
    """ground: lightness of the dark background, mapped to near white."""
    im, a = lab(name)
    light = a[..., 0].copy()
    t = np.clip((light - ground) / (100 - ground), 0, 1)
    a[..., 0] = 99 - 61 * t
    colour = np.clip((light - ground * 0.6) / (ground * 0.8 + 6), 0.18, 1) * 1.25
    a[..., 1:] *= colour[..., None]
    return im, save(name, a)


for src, dst, ground in (("cyber_new.png", "cyber-day.png", 5), ("encrypted_new.png", "encrypted-day.png", 6)):
    cv2.imwrite(IMG + dst, flip(src, ground)[1])

im, day = flip("tourism-new.png", 22)
mask = np.zeros(im.shape[:2], "uint8")
for quad in PHOTOS:
    pts = np.array([((x + 100) / 1600 * 1376, y / 1600 * 1376) for x, y in quad])
    cv2.fillPoly(mask, [np.round(pts).astype("int32")], 255)
m = (cv2.GaussianBlur(mask, (0, 0), 1.2) / 255)[..., None]
cv2.imwrite(IMG + "tourism-day.png", (im * m + day * (1 - m)).astype("uint8"))

im, a = lab("incentive-new.png")
a[..., 0] = 100 * (a[..., 0] / 100) ** 0.62
a[..., 1:] *= 1.15
cv2.imwrite(IMG + "incentive-day.png", save("incentive-new.png", a))
