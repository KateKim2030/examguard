# 앱 아이콘: 칠판색 바탕 + 빛나는 휴대폰(AI) + 빨간 돋보기.
#  icon-192/512.png = 둥근 모서리(투명 바깥), icon-maskable-512.png·apple-touch-icon.png = 꽉 찬 네모(안전 영역 안에 그림)
import sys
from PIL import Image, ImageDraw, ImageFont
S = 1024
def scene(pad):
    im = Image.new("RGBA", (S, S), "#1f3d36"); d = ImageDraw.Draw(im)
    k = (S - 2 * pad) / S
    P = lambda x, y: (pad + x * k, pad + y * k)
    R = lambda x0, y0, x1, y1: [*P(x0, y0), *P(x1, y1)]
    d.rectangle([0, P(0, 820)[1], S, S], fill="#a86a33")             # 책상(가장자리까지)
    d.ellipse(R(250, 380, 700, 830), fill="#2f6f8f")                  # 화면 빛
    d.rounded_rectangle(R(330, 300, 620, 820), radius=60 * k, fill="#1b1b1b")
    d.rounded_rectangle(R(360, 350, 590, 760), radius=24 * k, fill="#4fc3ff")
    try: f = ImageFont.truetype("C:/Windows/Fonts/malgunbd.ttf", int(170 * k))
    except OSError: f = ImageFont.load_default()
    d.text(P(475, 555), "AI", font=f, fill="#0b2a44", anchor="mm")
    d.line(R(700, 640, 860, 800), fill="#e8452c", width=int(70 * k))    # 돋보기 손잡이
    d.ellipse(R(470, 400, 760, 690), outline="#e8452c", width=int(48 * k))
    return im
def save(size, rounded, name, pad):
    im = scene(pad)
    if rounded:
        m = Image.new("L", (S, S), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, S - 1, S - 1], radius=int(S * .22), fill=255)
        im.putalpha(m)
    im.resize((size, size), Image.LANCZOS).save(f"{out}/{name}")
out = sys.argv[1] if len(sys.argv) > 1 else "."
save(192, True, "icon-192.png", 60); save(512, True, "icon-512.png", 60)
save(512, False, "icon-maskable-512.png", 190); save(180, False, "apple-touch-icon.png", 110)
