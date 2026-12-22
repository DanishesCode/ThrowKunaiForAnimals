"""Cuts the two Codex sheets (white shapes on black) into white PNGs with alpha, and draws the spark and the shockwave ring.
Run: python make_textures.py   (numpy and scipy only)"""
import os, struct, zlib
import numpy as np
from scipy.ndimage import gaussian_filter, zoom

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)

def read(path):
    data = open(path, "rb").read()
    pos, idat = 8, b""
    while pos < len(data):
        n, kind = struct.unpack(">I4s", data[pos:pos + 8])
        body = data[pos + 8:pos + 8 + n]
        if kind == b"IHDR":
            w, h, depth, color, _, _, lace = struct.unpack(">IIBBBBB", body)
        elif kind == b"IDAT":
            idat += body
        pos += 12 + n
    ch = {0: 1, 2: 3, 4: 2, 6: 4}[color]
    assert depth == 8 and lace == 0
    raw, stride, prev, rows = zlib.decompress(idat), w * ch, bytearray(w * ch), []
    for y in range(h):
        f = raw[y * (stride + 1)]
        row = bytearray(raw[y * (stride + 1) + 1:(y + 1) * (stride + 1)])
        if f == 2:
            row = bytearray(((np.frombuffer(bytes(row), np.uint8).astype(int) + np.frombuffer(bytes(prev), np.uint8)) & 255).astype(np.uint8).tobytes())
        elif f:
            for i in range(stride):
                a = row[i - ch] if i >= ch else 0
                b, c = prev[i], prev[i - ch] if i >= ch else 0
                if f == 1: p = a
                elif f == 3: p = (a + b) // 2
                else:
                    q = a + b - c
                    pa, pb, pc = abs(q - a), abs(q - b), abs(q - c)
                    p = a if pa <= pb and pa <= pc else b if pb <= pc else c
                row[i] = (row[i] + p) & 255
        rows.append(bytes(row)); prev = row
    img = np.frombuffer(b"".join(rows), np.uint8).reshape(h, w, ch).astype(float) / 255
    return img[..., :3].mean(2) if ch >= 3 else img[..., 0]

def write(name, alpha, grey=None):
    a = (np.clip(alpha, 0, 1) * 255).round().astype(np.uint8)
    g = np.full_like(a, 255) if grey is None else (np.clip(grey, 0, 1) * 255).round().astype(np.uint8)
    px = np.dstack([g, g, g, a])
    h, w = a.shape
    chunk = lambda k, d: struct.pack(">I", len(d)) + k + d + struct.pack(">I", zlib.crc32(k + d))
    raw = b"".join(b"\0" + px[y].tobytes() for y in range(h))
    open(os.path.join(OUT, name + ".png"), "wb").write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))
    print(f"{name}.png {w}x{h} solid {(a > 200).mean():.0%}, edge max {max(a[0].max(), a[-1].max(), a[:, 0].max(), a[:, -1].max())}")

def crop(img, y0, y1, x0, x1, w, h, square):
    """Shape's bounding box inside the cell (fractions), fitted into w x h with a clear border."""
    H, W = img.shape
    part = img[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)]
    ys, xs = np.where(part > 0.12)
    part = part[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    pad = 4
    fw, fh = w - 2 * pad, h - 2 * pad
    sx, sy = fw / part.shape[1], fh / part.shape[0]
    if square: sx = sy = min(sx, sy)
    part = gaussian_filter(part, (0.4 / sy if sy < 1 else 0, 0.4 / sx if sx < 1 else 0))
    small = zoom(part, (sy, sx), order=1)
    out = np.zeros((h, w))
    y, x = (h - small.shape[0]) // 2, (w - small.shape[1]) // 2
    out[y:y + small.shape[0], x:x + small.shape[1]] = small
    return out

lift = lambda a: np.clip((a - 0.04) / 0.9, 0, 1)  # near-black noise to 0, near-white to 1
one, two = read(os.path.join(HERE, "sheet1.png")), read(os.path.join(HERE, "sheet2.png"))
write("ground_crack", lift(crop(one, 0, .5, 0, .5, 512, 512, True)))
write("star_glint", lift(crop(one, 0, .5, .5, 1, 256, 256, True)))
puff = crop(one, .5, 1, 0, .5, 256, 256, True)
write("smoke_puff", np.clip(puff / 0.6, 0, 1), np.where(puff > 0.03, np.clip(puff / np.clip(puff / 0.6, 1e-3, 1), 0.6, 1), 1))
write("snowflake", lift(crop(one, .5, 1, .5, 1, 128, 128, True)))
write("speedline", lift(crop(two, .05, .2, 0, 1, 512, 64, False)))
write("sunburst_ray", lift(crop(two, .25, .5, 0, 1, 512, 128, False)))
write("slash_ribbon", lift(crop(two, .5, .75, 0, 1, 512, 128, False)))
y, x = np.mgrid[0:256, 0:256]
u, v = np.abs(x - 127.5) / 122, np.abs(y - 127.5) / 122
write("spark", np.clip((1 - u ** 0.62 - v ** 0.62) * 40, 0, 1))  # four-pointed glint
y, x = np.mgrid[0:512, 0:512]
r = np.hypot(x - 255.5, y - 255.5) / 256
write("shockwave_ring", np.clip((0.97 - r) * 90, 0, 1) * np.clip((r - 0.62) / 0.3, 0, 1) ** 2.2)
