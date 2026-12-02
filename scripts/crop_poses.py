"""把 anan-poses.png（2 排 x 3 欄）裁成 6 張透明背景的姿勢圖。"""
import sys
from collections import deque
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets/mascot/anan-poses.png"
NAMES = ["point", "stop", "ok", "think", "panic", "wave"]
WHITE = 235  # RGB 都高於此值視為背景白

def remove_white_from_edges(im):
    """從圖片四邊做 flood fill，只把『連到邊緣的白色』變透明，身體內部的白色保留。"""
    im = im.convert("RGBA")
    w, h = im.size
    px = im.load()
    seen = bytearray(w * h)
    q = deque()
    for x in range(w):
        q.append((x, 0)); q.append((x, h - 1))
    for y in range(h):
        q.append((0, y)); q.append((w - 1, y))
    while q:
        x, y = q.popleft()
        i = y * w + x
        if seen[i]:
            continue
        seen[i] = 1
        r, g, b, a = px[x, y]
        if r >= WHITE and g >= WHITE and b >= WHITE:
            px[x, y] = (255, 255, 255, 0)
            for nx, ny in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                if 0 <= nx < w and 0 <= ny < h and not seen[ny*w+nx]:
                    q.append((nx, ny))
    return im

def find_row_split(im):
    """在圖片中段找一條整行都是白色的分隔線，避免切到上下兩排的圖。"""
    W, H = im.size
    px = im.load()
    best = []
    for y in range(int(H * 0.35), int(H * 0.65)):
        if all(min(px[x, y]) >= WHITE for x in range(W)):
            best.append(y)
    if not best:
        return H // 2
    # 取最長連續白色區段的中間
    runs, start = [], best[0]
    for a, b in zip(best, best[1:] + [None]):
        if b != a + 1:
            runs.append((start, a)); start = b
    s, e = max(runs, key=lambda t: t[1] - t[0])
    return (s + e) // 2

def main():
    im = Image.open(SRC).convert("RGB")
    W, H = im.size
    cw = W / 3
    split = find_row_split(im)
    rows = [(0, split), (split, H)]
    for idx, name in enumerate(NAMES):
        r, c = divmod(idx, 3)
        cell = im.crop((int(c*cw), rows[r][0], int((c+1)*cw), rows[r][1]))
        cell = remove_white_from_edges(cell)
        bbox = cell.getbbox()
        if bbox:
            pad = 8
            bbox = (max(bbox[0]-pad,0), max(bbox[1]-pad,0),
                    min(bbox[2]+pad,cell.width), min(bbox[3]+pad,cell.height))
            cell = cell.crop(bbox)
        out = ROOT / f"assets/mascot/anan-{name}.png"
        cell.save(out)
        print(out.name, cell.size)

if __name__ == "__main__":
    main()
