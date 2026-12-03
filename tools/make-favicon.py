#!/usr/bin/env python3
"""두란노교회 파비콘 생성 스크립트

원본: assets/logo-d-symbol.png (공식 로고 왼쪽 D 심볼, 투명 배경)
결과: assets/favicon-32.png, favicon-192.png, favicon-512.png,
      apple-touch-icon.png, favicon.ico  (+ 저장소 루트 favicon.ico)

색: 두란노 블루 #0B5FA5 바탕 + 공식 오렌지 D 심볼
브라우저 탭은 흰색·검은색 어느 쪽이든 바탕이 보이므로, 흰 여백 대신 교회 파란색
타일을 깔아 16px에서도 형체가 남도록 했습니다.

사용법:  python3 tools/make-favicon.py   (저장소 루트에서 실행)
"""
import base64
import os
import shutil

from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
BLUE = (11, 95, 165, 255)
MARK_RATIO = 0.88


def load_mark():
    mark = Image.open(os.path.join(ASSETS, "logo-d-symbol.png")).convert("RGBA")
    return mark.crop(mark.getbbox())


MARK = load_mark()
MW, MH = MARK.size


def tile(size, ratio=MARK_RATIO, radius_ratio=0.22, bg=BLUE):
    side = int(size * ratio)
    scale = min(side / MW, side / MH)
    w, h = int(MW * scale), int(MH * scale)
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=int(size * radius_ratio), fill=bg)
    img.alpha_composite(MARK.resize((w, h), Image.LANCZOS), ((size - w) // 2, (size - h) // 2))
    return img


def main():
    tile(32).save(os.path.join(ASSETS, "favicon-32.png"))
    tile(192).save(os.path.join(ASSETS, "favicon-192.png"))
    tile(512).save(os.path.join(ASSETS, "favicon-512.png"))

    # iOS 홈화면 아이콘: 모서리를 iOS가 다루므로 꽉 찬 사각형
    size = 180
    side = int(size * 0.80)
    scale = min(side / MW, side / MH)
    w, h = int(MW * scale), int(MH * scale)
    apple = Image.new("RGBA", (size, size), BLUE)
    apple.alpha_composite(MARK.resize((w, h), Image.LANCZOS), ((size - w) // 2, (size - h) // 2))
    apple.convert("RGB").save(os.path.join(ASSETS, "apple-touch-icon.png"))

    frames = [tile(256, r).resize((s, s), Image.LANCZOS) for s, r in [(16, 0.92), (32, 0.90), (48, 0.89)]]
    ico = os.path.join(ASSETS, "favicon.ico")
    frames[0].save(ico, format="ICO", sizes=[(16, 16), (32, 32), (48, 48)], append_images=frames[1:])
    shutil.copyfile(ico, os.path.join(ROOT, "favicon.ico"))

    b64 = base64.b64encode(open(os.path.join(ASSETS, "favicon-32.png"), "rb").read()).decode()
    with open(os.path.join(ROOT, "tools", "favicon-32.b64"), "w") as f:
        f.write(b64)
    print("favicon files written. data URI length:", len(b64))


if __name__ == "__main__":
    main()
