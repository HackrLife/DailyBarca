"""Makes a small moving picture for every video in the editions, so the daily email can show it.

Email can't play video. For a YouTube video this takes the three still frames YouTube publishes for it and turns
them into a slow GIF with a play button; the email links it to the video. For a video in an X post (two newest
editions only) it is the post's cover picture with a play button that pulses. Files: img/video/ID.gif and
img/video/x-ID.gif, each made once.
It never stops the build: a video whose frames can't be fetched is skipped and the email uses a still picture.

  python scripts/video_gifs.py [--out .]
"""
import glob
import io
import json
import os
import re
import sys
import urllib.request

from PIL import Image, ImageDraw

W, H = 544, 306
OUT = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else '.'


def fetch(url):
    try:
        with urllib.request.urlopen(url, timeout=20) as r:
            return Image.open(io.BytesIO(r.read())).convert('RGB')
    except Exception:
        return None


def fit(im):
    """Cuts the picture to 16:9, which also removes the black bars YouTube adds to 4:3 frames."""
    w, h = im.size
    if w * 9 > h * 16:
        n = h * 16 // 9
        im = im.crop(((w - n) // 2, 0, (w + n) // 2, h))
    else:
        n = w * 9 // 16
        im = im.crop((0, (h - n) // 2, w, (h + n) // 2))
    return im.resize((W, H), Image.LANCZOS)


def play(im, k=1):
    big = Image.new('RGBA', (W * 4, H * 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    x, y = W * 2, H * 2
    r = 136 * k
    d.ellipse((x - r, y - r, x + r, y + r), fill=(165, 0, 68, 235), outline='white', width=14)
    d.polygon([(x - 42 * k, y - 66 * k), (x - 42 * k, y + 66 * k), (x + 74 * k, y)], fill='white')
    im = im.convert('RGBA')
    im.alpha_composite(big.resize((W, H), Image.LANCZOS))
    return im.convert('RGB')


def make(video, path):
    for kind in ('maxres', 'sd', 'hq'):
        frames = [f for f in (fetch(f'https://i.ytimg.com/vi/{video}/{kind}{n}.jpg') for n in (1, 2, 3)) if f and f.width > 200]
        if len(frames) == 3:
            break
    else:
        return False
    save([play(fit(f)) for f in frames], path, 1100)
    return True


def make_x(post, path):
    try:
        with urllib.request.urlopen(f'https://cdn.syndication.twimg.com/tweet-result?id={post}&token=a', timeout=20) as r:
            media = json.load(r).get('mediaDetails') or []
    except Exception as e:
        print(f'x-{post}: X could not be read ({type(e).__name__}: {e})')
        return False
    cover = next((m['media_url_https'] for m in media if m.get('type') in ('video', 'animated_gif')), None)
    im = fetch(cover) if cover else None
    if not im:
        print(f'x-{post}: read, {"cover picture could not be fetched" if cover else "no video, media: " + (", ".join(m.get("type", "?") for m in media) or "none")}')
        return False
    save([play(fit(im), k) for k in (1, 1.08, 1.16, 1.08)], path, 300)
    return True


def save(frames, path, ms):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # Pillow only blends colours when it is handed a palette, so each frame is matched to its own.
    frames = [f.quantize(palette=f.quantize(200), dither=Image.Dither.FLOYDSTEINBERG) for f in frames]
    frames[0].save(path + '.part', format='GIF', save_all=True, append_images=frames[1:], duration=ms, loop=0, optimize=True)
    os.replace(path + '.part', path)


if __name__ == '__main__':
    todo = {}
    for page in sorted(glob.glob('content/editions/*.md')) + sorted(glob.glob('editions/*.html')):
        for a, b in re.findall(r'^yt: ([\w-]{11})\b|youtube-nocookie\.com/embed/([\w-]{11})', open(page, encoding='utf-8').read(), re.M):
            todo[a or b] = (make, a or b)
    for page in sorted(glob.glob('content/editions/*.md'))[-2:]:
        for post in re.findall(r'^x: (\d+)', open(page, encoding='utf-8').read(), re.M):
            todo['x-' + post] = (make_x, post)
    for name, (how, key) in todo.items():
        path = os.path.join(OUT, 'img', 'video', name + '.gif')
        if os.path.exists(path):
            continue
        try:
            made = how(key, path)
        except Exception as e:
            print(f'{name}: {type(e).__name__}: {e}')
            made = False
        if os.path.exists(path + '.part'):
            os.remove(path + '.part')
        print(name, f'made, {os.path.getsize(path) // 1024} KB' if made else 'skipped')
