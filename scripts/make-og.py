#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成两版封面：

- docs/public/banner.png   1500x500（3:1）  —— GitHub README 横幅
- docs/public/og-image.png 1200x630（1.91:1）—— 社交分享卡片 og:image

视觉规范（2026-12-30）：
- 主色 #253b70 深夜深蓝，辅助 #48b8d0 浅青蓝
- 中性 #f5f7fa 文字白、#96a3ba 次要文字、#70809a 最弱文字
- 低饱和、无刺眼渐变、无对勾图标；细网格 + 细线节点/数据流
- 圆角统一 8px；文字层级：大粗标题 → 灰色副标题 → 小号标签 → 最弱域名
"""
from PIL import Image, ImageDraw, ImageFont
import os

NAVY = (37, 59, 112)        # #253b70
NAVY_DARK = (24, 40, 80)
CYAN = (72, 184, 208)       # #48b8d0
WHITE = (245, 247, 250)     # #f5f7fa
GREY = (150, 163, 186)
GREY_DIM = (112, 128, 152)
RADIUS = 8

F_BOLD = "C:/Windows/Fonts/msyhbd.ttc"
F_MID = "C:/Windows/Fonts/msyh.ttc"
F_MONO = "C:/Windows/Fonts/consola.ttf"

TAGS = ["13 章", "12 个动手 Lab", "4 条阅读路线", "支持离线查阅"]


def font(path, size, index=0):
    try:
        return ImageFont.truetype(path, size, index=index)
    except Exception:
        return ImageFont.truetype(F_MID, size)


def vertical_gradient(w, h, c1, c2):
    base = Image.new("RGB", (w, h), c1)
    d = ImageDraw.Draw(base)
    for y in range(h):
        t = y / max(1, h - 1)
        col = tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
        d.line([(0, y), (w, y)], fill=col)
    return base.convert("RGBA")


def node_icon(img, cx, cy, size):
    layer = Image.new("RGBA", (size * 2, size * 2), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    pts = [(size * 0.5, size * 1.0), (size * 1.25, size * 0.55),
           (size * 1.55, size * 1.35), (size * 0.85, size * 1.55)]
    for i in range(4):
        ld.line([pts[i], pts[(i + 1) % 4]],
                fill=(72, 184, 208, 200 if i < 3 else 130), width=2)
    for (px, py) in pts:
        ld.ellipse([px - 5, py - 5, px + 5, py + 5],
                   fill=(245, 247, 250), outline=(72, 184, 208, 220), width=2)
    img.alpha_composite(layer, (cx - size, cy - size))


def draw_cover(path, W, H, L):
    img = vertical_gradient(W, H, NAVY_DARK, NAVY)

    # 细网格（低透明度，不抢文字）
    grid = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grid)
    for x in range(0, W, 48):
        gd.line([(x, 0), (x, H)], fill=(255, 255, 255, 9), width=1)
    for y in range(0, H, 48):
        gd.line([(0, y), (W, y)], fill=(255, 255, 255, 9), width=1)
    img.alpha_composite(grid)

    # 右侧细线数据流
    flow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(flow)
    paths = [
        [(0.575 * W, 0.83 * H), (0.68 * W, 0.75 * H), (0.78 * W, 0.78 * H),
         (0.90 * W, 0.68 * H), (1.0 * W, 0.72 * H)],
        [(0.60 * W, 0.92 * H), (0.75 * W, 0.87 * H), (0.87 * W, 0.89 * H),
         (1.0 * W, 0.81 * H)],
        [(0.63 * W, 0.60 * H), (0.75 * W, 0.55 * H), (0.85 * W, 0.59 * H),
         (1.0 * W, 0.52 * H)],
    ]
    for pts in paths:
        fd.line(pts, fill=(72, 184, 208, 46), width=2)
    for pts in paths:
        for (x, y) in pts[1:-1]:
            fd.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(72, 184, 208, 90))
            fd.ellipse([x - 8, y - 8, x + 8, y + 8],
                       outline=(72, 184, 208, 40), width=1)
    img.alpha_composite(flow)

    d = ImageDraw.Draw(img)
    x = L["pad"]
    node_icon(img, x + L["icon"], 20 + L["icon"], L["icon"])
    d = ImageDraw.Draw(img)
    d.text((x + L["icon"] * 2 + 14, 20 + L["icon"] - L["brand_size"] * 0.72),
           "AI 通关手册", font=font(F_BOLD, L["brand_size"]), fill=WHITE)

    d.text((x, L["title_y"]), "从 0 到 1 学透 AI",
           font=font(F_BOLD, L["title"]), fill=WHITE)
    d.text((x + 4, L["sub_y"]), "原理讲透・工具会用・动手能做・边界清楚",
           font=font(F_MID, L["sub"]), fill=GREY)

    f_tag = font(F_MID, L["tag"])
    tx, ty = x + 4, L["tags_y"]
    for t in TAGS:
        tb = d.textbbox((0, 0), t, font=f_tag)
        tw, th = tb[2] - tb[0], tb[3] - tb[1]
        cw, ch = tw + 32, th + 16
        layer = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        ImageDraw.Draw(layer).rounded_rectangle(
            [0, 0, cw - 1, ch - 1], radius=8,
            fill=(72, 184, 208, 28), outline=(72, 184, 208, 96), width=1)
        img.alpha_composite(layer, (tx, ty))
        d = ImageDraw.Draw(img)
        d.text((tx + 16, ty + 8 - 3), t, font=f_tag, fill=(198, 226, 238))
        tx += cw + 10

    d.text((x + 4, L["dom_y"]), "ai-playbook-nfg.pages.dev",
           font=font(F_MONO, L["dom"]), fill=GREY_DIM)

    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, W - 1, H - 1],
                                           radius=RADIUS, fill=255)
    img.putalpha(mask)
    img.save(path, "PNG", optimize=True)
    print("saved", os.path.basename(path), W, "x", H,
          os.path.getsize(path), "bytes")


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "docs", "public")

# 1200x630 —— 社交卡片（宽松）
draw_cover(os.path.join(PUB, "og-image.png"), 1200, 630, dict(
    pad=96, icon=30, brand_size=30,
    title=84, title_y=168, sub=26, sub_y=288,
    tag=19, tags_y=372, dom=21, dom_y=512))

# 1500x500 —— GitHub 横幅（3:1，紧凑）
draw_cover(os.path.join(PUB, "banner.png"), 1500, 500, dict(
    pad=84, icon=26, brand_size=26,
    title=72, title_y=110, sub=23, sub_y=214,
    tag=18, tags_y=290, dom=19, dom_y=430))
