"""Turn the project's pictogram animations (1080x1080 MP4, ink on cream) into transparent PNG frames
recoloured for dark reel themes.  usage: python3 reel/anim.py <dir with name.mp4> <out dir> name [name ...] [--ink]"""
import sys, subprocess, pathlib
import numpy as np
from PIL import Image

CREAM, GOLD = np.array((243, 236, 221), np.float32), np.array((229, 169, 59), np.float32)
SIZE = 720

def lum(c): return c[..., 0] * .299 + c[..., 1] * .587 + c[..., 2] * .114

INK = np.array((20, 20, 20), np.float32)

def convert(src, out, fg=CREAM):
    out.mkdir(parents=True, exist_ok=True)
    raw = subprocess.check_output(['ffmpeg', '-loglevel', 'error', '-i', str(src), '-vf', f'scale={SIZE}:{SIZE}:flags=lanczos',
                                   '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
    frames = np.frombuffer(raw, np.uint8).reshape(-1, SIZE, SIZE, 3)
    bg = frames[0][4, 4].astype(np.float32)
    lbg, link, lgold = float(lum(bg)), 20.0, float(lum(GOLD))
    for i, fr in enumerate(frames):
        p = fr.astype(np.float32)
        base = bg[0] - bg[2]
        g = np.clip((p[..., 0] - p[..., 2] - base - 6) / (GOLD[0] - GOLD[2] - base - 6), 0, 1)
        k = np.clip(((1 - g) * lbg + g * lgold - lum(p)) / (lbg - link), 0, 1)
        a = np.clip(k + g, 0, 1)
        a[a < .04] = 0
        col = (k[..., None] * fg + g[..., None] * GOLD) / np.maximum(k + g, 1e-3)[..., None]
        rgba = np.dstack([np.clip(col, 0, 255), a * 255]).astype(np.uint8)
        Image.fromarray(rgba, 'RGBA').save(out / f'{i:04d}.png', compress_level=1)
    return len(frames)

if __name__ == '__main__':
    ink = '--ink' in sys.argv                      # dark ink for the light themes (news, cream): folders are named <name>_ink
    args = [a for a in sys.argv[1:] if a != '--ink']
    src, dst = pathlib.Path(args[0]), pathlib.Path(args[1])
    for n in args[2:]:
        print(n, convert(src / f'{n}.mp4', dst / (n + '_ink' if ink else n), INK if ink else CREAM))
