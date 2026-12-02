"""Render a 30-second Orvyan demo video: a call conversation animating on brand colours, with soft music.
Frames are drawn with PIL, encoded with ffmpeg. No stock footage, no copyrighted audio."""
import math, subprocess, wave, struct, pathlib, shutil

W, H = 1920, 1080
FPS = 30
DUR = 32
OUT = pathlib.Path("out/assets/video")
OUT.mkdir(parents=True, exist_ok=True)
TMP = pathlib.Path("/tmp/vidframes")
if TMP.exists():
    shutil.rmtree(TMP)
TMP.mkdir(parents=True)

# brand
BONE = (251, 250, 247)
INK = (12, 35, 64)
TEAL = (11, 122, 128)
AMBER = (242, 163, 58)
MUTED = (107, 114, 128)
WHITE = (255, 255, 255)
LINE = (226, 224, 218)

from PIL import Image, ImageDraw, ImageFont

FONTS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]
def font(size, bold=True):
    try:
        return ImageFont.truetype(FONTS[0] if bold else FONTS[1], size)
    except Exception:
        return ImageFont.load_default()

# the call: (who, text, start_second)
SCRIPT = [
    ("a", "Thanks for calling Northside Plumbing, this is Eric. How can I help?", 2.0),
    ("u", "Hi, my kitchen sink is leaking badly.", 7.5),
    ("a", "Sorry to hear that. Is water flowing right now?", 12.0),
    ("u", "Yes, it is pooling under the cabinet.", 16.5),
    ("a", "I am flagging this as urgent. What is your name and address?", 20.5),
    ("u", "Sara Malik, 14 Elm Road.", 25.0),
    ("a", "Booked. An engineer will call you within the hour. Confirmation is on its way.", 28.0),
]


def rounded(d, box, r, fill, outline=None, width=2):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def frame(t):
    img = Image.new("RGB", (W, H), BONE)
    d = ImageDraw.Draw(img)
    # soft top wash
    for y in range(0, 420):
        a = int(14 * (1 - y / 420))
        d.line([(0, y), (W, y)], fill=(251 - a, 250 - a, 247 - a))

    # header: logo mark + name
    d.ellipse([90, 70, 134, 114], outline=TEAL, width=9)
    d.ellipse([106, 86, 118, 98], fill=AMBER)
    d.text((150, 76), "Orvyan Tech", font=font(38), fill=INK)
    d.text((W - 470, 84), "Live demo · AI voice agent", font=font(28, False), fill=MUTED)

    # headline
    d.text((90, 165), "It answers, books and flags the emergency.", font=font(58), fill=INK)
    d.text((90, 240), "No voicemail. No hold music. No missed job.", font=font(34, False), fill=MUTED)

    # call card
    rounded(d, [90, 320, W - 90, H - 90], 34, WHITE, LINE, 2)
    d.text((130, 352), "Incoming call · 00:%02d" % int(min(t, 59)), font=font(26, False), fill=MUTED)
    # status dot
    d.ellipse([W - 200, 356, W - 178, 378], fill=(34, 197, 94) if t > 1 else MUTED)
    d.text((W - 165, 352), "Live", font=font(26), fill=MUTED)

    # bubbles
    y = 410
    shown = 0
    for who, text, start in SCRIPT:
        if t < start:
            break
        shown += 1
        f = font(34, False)
        lines = wrap(d, text, f, 980)
        bh = 34 * len(lines) + 44
        if who == "a":
            box = [130, y, 130 + 1040, y + bh]
            rounded(d, box, 26, (240, 249, 249))
            d.text((160, y + 20), "Eric · AI agent", font=font(22), fill=TEAL)
            ty = y + 20 + 32
        else:
            box = [W - 130 - 1040, y, W - 130, y + bh]
            rounded(d, box, 26, INK)
            d.text((box[0] + 30, y + 20), "Caller", font=font(22), fill=(190, 200, 214))
            ty = y + 20 + 32
        for ln in lines:
            d.text((box[0] + 30, ty), ln, font=f, fill=INK if who == "a" else WHITE)
            ty += 34
        y += bh + 18
        if y > H - 260:
            break

    # bottom status
    if t > 1:
        bars_x = 140
        for i in range(18):
            hh = 10 + int(16 * abs(math.sin(t * 3 + i * 0.7)))
            col = TEAL if i < 12 else (200, 210, 210)
            d.rounded_rectangle([bars_x + i * 16, H - 150 - hh // 2, bars_x + i * 16 + 8, H - 150 + hh // 2], 4, fill=col)
    label = "Listening" if 1 < t < 2 else ("Eric is speaking" if t > 2 else "Ready")
    d.text((460, H - 168), label, font=font(26, False), fill=MUTED)
    d.text((W - 300, H - 168), "orvyantech.com", font=font(26), fill=MUTED)
    return img


def music(path, dur):
    """Soft piano-ish arpeggio, synthesised. No samples, no copyright."""
    sr = 44100
    n = int(sr * dur)
    buf = [0.0] * n
    # Am - F - C - G, gentle
    chords = [[220.0, 261.6, 329.6], [174.6, 220.0, 261.6], [261.6, 329.6, 392.0], [196.0, 246.9, 293.7]]
    step = 0.5
    i = 0
    tt = 0.0
    while tt < dur:
        ch = chords[int(tt / 4) % 4]
        for k, fr in enumerate(ch):
            start = int((tt + k * 0.06) * sr)
            length = int(1.6 * sr)
            for s in range(length):
                if start + s >= n:
                    break
                env = math.exp(-3.2 * s / sr) * (1 - math.exp(-80 * s / sr))
                buf[start + s] += 0.16 * env * math.sin(2 * math.pi * fr * s / sr)
        tt += step
        i += 1
    # gentle fade in/out and soft limit
    for s in range(n):
        g = 1.0
        if s < sr * 1.5:
            g = s / (sr * 1.5)
        if s > n - sr * 2:
            g = max(0.0, (n - s) / (sr * 2))
        buf[s] *= g * 0.55
    with wave.open(str(path), "w") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, v)) * 32767)) for v in buf))


print("rendering frames…")
for i in range(FPS * DUR):
    t = i / FPS
    frame(t).save(TMP / f"f{i:05d}.png")

print("synthesising music…")
music("/tmp/demo_music.wav", DUR)

print("encoding…")
cmd = [
    "ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", str(TMP / "f%05d.png"),
    "-i", "/tmp/demo_music.wav",
    "-c:v", "libx264", "-preset", "slow", "-crf", "23", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart",
    str(OUT / "orvyan-demo.mp4"),
]
r = subprocess.run(cmd, capture_output=True, text=True)
print("encode:", "ok" if r.returncode == 0 else r.stderr[-400:])

# poster frame at 9s
frame(9.0).save(OUT / "orvyan-demo-poster.jpg", quality=88)
sz = (OUT / "orvyan-demo.mp4").stat().st_size
print("video MB:", round(sz / 1048576, 2))
