# تعديلات فيديو 39 (Bassam) — بوكس ماب
import subprocess, numpy as np, cv2
from PIL import Image

SRC = '/home/claude/dl/BOXMAP_v2_s39_bassam.mp4'
S35 = '/home/claude/uiv2/final3/BOXMAP_v2_s35_lens.mp4'
OUTV = '/home/claude/dl/v_noaudio.mp4'
W, H, FPS = 1080, 1920, 30
NAVY = np.array([0x1F, 0x15, 0x46], np.uint8)
BGP = np.array([155, 133, 246], np.float32)

O = 26.69          # بداية الختامية (نهاية الصوت + 0.35)
FREEZE = 25.95     # تثبيت لقطة الفان لين بداية الختامية
S35_OUT = 24.06    # بداية ختامية 35
S35_END = 27.6667
TOTAL = O + (S35_END - S35_OUT)

# ---------- الشعار ----------
logo = np.asarray(Image.open('/home/claude/boxmap-videos/toolkit/BOXMAP_logo_horizontal.png').convert('RGBA')).astype(np.float32)
LET = [(2, 292), (334, 712), (712, 1023), (1056, 1409), (1435, 1766), (1792, 2075)]

def scaled(arr, w):
    h = int(round(arr.shape[0] * w / arr.shape[1]))
    return cv2.resize(arr, (w, h), interpolation=cv2.INTER_AREA)

# شعار المشهد 19: الأساسي كامل، MAP أبيض عشان يبان على البنفسجي
logoB = logo.copy()
rgb = logoB[:, :, :3]
purple = (rgb[:, :, 2] - rgb[:, :, 0] > 80) & (rgb[:, :, 0] > 90)
rgb[purple] = 255
LW_B = 860; sB = LW_B / logo.shape[1]
logoB_s = scaled(logoB, LW_B)
LB_X = (W - LW_B) // 2; LB_Y = 360

# شعار المشهد 20: الجزء الإنجليزي بس، أبيض
top = logo[0:300].copy(); top[:, :, :3] = 255
LW_C = 900
logoC_s = scaled(top, LW_C)
LC_X = (W - LW_C) // 2; LC_Y = 815 - logoC_s.shape[0] // 2

def comp(frame, rgba, x, y, alpha=1.0):
    h, w = rgba.shape[:2]
    x0, y0 = max(x, 0), max(y, 0); x1, y1 = min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0: return
    sub = rgba[y0 - y:y1 - y, x0 - x:x1 - x]
    a = sub[:, :, 3:4] / 255.0 * alpha
    reg = frame[y0:y1, x0:x1].astype(np.float32)
    frame[y0:y1, x0:x1] = (reg * (1 - a) + sub[:, :, :3] * a).astype(np.uint8)

def ease(u): u = min(max(u, 0), 1); return 1 - (1 - u) ** 3

# ---------- التعديلات ----------
def fix_stack(f):            # شيل BOXMAP المتكررة (16.3–18.2)
    x0, x1, y0, y1 = 450, 630, 230, 410
    reg = f[y0:y1, x0:x1]
    L = cv2.cvtColor(reg, cv2.COLOR_RGB2GRAY)
    m = (L > 175).astype(np.uint8) * 255
    if m.sum() == 0: return f
    m = cv2.dilate(m, np.ones((5, 5), np.uint8))
    bgr = cv2.cvtColor(reg, cv2.COLOR_RGB2BGR)
    out = cv2.inpaint(bgr, m, 5, cv2.INPAINT_TELEA)
    f[y0:y1, x0:x1] = cv2.cvtColor(out, cv2.COLOR_BGR2RGB)
    return f

def fix_box(f, t):            # 18.667–19.867: شيل BOX MAP وحط الشعار حرف حرف
    x0, x1, y0, y1 = 200, 880, 180, 920
    reg = f[y0:y1, x0:x1].astype(np.int32)
    blu = reg[:, :, 2] - np.maximum(reg[:, :, 0], reg[:, :, 1])
    m = (reg[:, :, 2] - reg[:, :, 0]) > 12
    reg[m] = BGP.astype(np.int32)
    nb = (np.abs(reg - BGP.astype(np.int32)).sum(2) > 30).astype(np.uint8)
    k, lab, st, _ = cv2.connectedComponentsWithStats(nb, 8)
    small = np.isin(lab, [i for i in range(1, k) if st[i, cv2.CC_STAT_AREA] < 400])
    reg[small] = BGP.astype(np.int32)
    f[y0:y1, x0:x1] = reg.astype(np.uint8)
    T0, DT, DUR = 19.00, 0.085, 0.16
    for i, (a, b) in enumerate(LET):
        u = ease((t - (T0 + i * DT)) / DUR)
        if u <= 0: continue
        xa, xb = int(a * sB), int(b * sB) + 1
        piece = logoB_s[0:int(300 * sB) + 1, xa:xb]
        comp(f, piece, LB_X + xa, LB_Y + int((1 - u) * 24), u)
    u = ease((t - (T0 + len(LET) * DT + 0.05)) / 0.18)
    if u > 0:
        y335 = int(335 * sB)
        comp(f, logoB_s[y335:], LB_X, LB_Y + y335 + int((1 - u) * 14), u)
    return f

CMASK = None
def build_cmask():
    import subprocess
    b = subprocess.run(['ffmpeg','-v','error','-i',SRC,'-vf','select=eq(n\\,605)','-vsync','0','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    g = np.frombuffer(b,np.uint8).reshape(H,W,3)[670:960,0:1080].astype(np.int32)
    L = g.mean(2); sat = g.max(2)-g.min(2)
    m = ((L > 150) & (sat < 90)).astype(np.uint8)*255
    return cv2.dilate(m, np.ones((11,11),np.uint8))
def fix_serif(f, t):          # 19.867–20.467: شيل BOXMAP الكبيرة وحط الشعار أبيض بدون العربي
    x0, x1, y0, y1 = 0, 1080, 670, 960
    reg = f[y0:y1, x0:x1]
    global CMASK
    if CMASK is None: CMASK = build_cmask()
    g = reg.astype(np.float32); L = g.mean(2); sat = g.max(2) - g.min(2)
    Lr = L - cv2.GaussianBlur(L, (0, 0), 12)
    m2 = (((Lr > 12) & (sat < 120)) | ((L > 140) & (sat < 100))).astype(np.uint8) * 255
    m = cv2.bitwise_or(CMASK, cv2.dilate(m2, np.ones((9, 9), np.uint8)))
    bgr = cv2.cvtColor(reg, cv2.COLOR_RGB2BGR)
    out = cv2.inpaint(bgr, m, 7, cv2.INPAINT_TELEA)
    f[y0:y1, x0:x1] = cv2.cvtColor(out, cv2.COLOR_BGR2RGB)
    u = ease((t - 596/30) / 0.12 + 0.4)
    s = 0.94 + 0.06 * u
    lw = int(LW_C * s); im = scaled(top, lw)
    comp(f, im, (W - lw) // 2, 815 - im.shape[0] // 2, u)
    return f

def reader(path, ss=0.0):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', path, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()

enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', OUTV], stdin=subprocess.PIPE)
NTOT = int(round(TOTAL * FPS))
src = reader(SRC); s35 = reader(S35, S35_OUT + 0.45)
frozen = None; last = None
for n in range(NTOT):
    t = n / FPS
    if t < O:
        f = next(src)
        if t >= FREEZE:
            if frozen is None: frozen = last.copy() if last is not None else f.copy()
            f = frozen.copy()
        else:
            if 489 <= n <= 546: f = fix_stack(f)
            elif 560 <= n <= 595: f = fix_box(f, t)
            elif 596 <= n <= 613: f = fix_serif(f, t)
            last = f
    elif t - O < 0.45:
        f = frozen.copy()
        hh = int(H * ease((t - O - 0.05) / 0.4))
        if hh > 0: f[H - hh:] = NAVY
    else:
        try: f = next(s35)
        except StopIteration: f = last35
        last35 = f
    enc.stdin.write(f.tobytes())
enc.stdin.close(); enc.wait()
print('TOTAL', round(TOTAL, 3), NTOT)
