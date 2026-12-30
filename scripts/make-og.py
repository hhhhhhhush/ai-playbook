#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成两版封面（居中排版，左右留白对称）：

- docs/public/og-image.png 1200x630  —— 社交分享卡片
- docs/public/banner.png   1500x500  —— GitHub README 横幅

视觉规范：
- 主色 #253b70 深夜深蓝，辅助 #48b8d0 浅青蓝
- 中性 #f5f7fa / #96a3ba / #70809a
- 低饱和、无刺眼渐变、无对勾图标；细网格 + 细线节点数据流
- 文字层级：大粗标题 → 灰色副标题 → 小号标签 → 最弱域名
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


def text_w(d, s, f):
    b = d.textbbox((0, 0), s, font=f)
    return b[2] - b[0], b[3] - b[1]


def draw_cover(path, W, H, L):
    img = vertical_gradient(W, H, NAVY_DARK, NAVY)

    # 细网格
    grid = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grid)
    for x in range(0, W, 48):
        gd.line([(x, 0), (x, H)], fill=(255, 255, 255, 9), width=1)
    for y in range(0, H, 48):
        gd.line([(0, y), (W, y)], fill=(255, 255, 255, 9), width=1)
    img.alpha_composite(grid)

    # 左右对称的细线数据流（不挡文字，留白对称）
    flow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(flow)
    left_paths = [
        [(0.03 * W, 0.80 * H), (0.12 * W, 0.68 * H), (0.20 * W, 0.72 * H), (0.27 * W, 0.62 * H)],
        [(0.02 * W, 0.52 * H), (0.10 * W, 0.42 * H), (0.18 * W, 0.46 * H), (0.25 * W, 0.38 * H)],
    ]
    right_paths = [[(W - x, y) for (x, y) in pts] for pts in left_paths]
    paths = left_paths + right_paths
    for pts in paths:
        fd.line(pts, fill=(72, 184, 208, 42), width=2)
    for pts in paths:
        for (x, y) in pts[1:]:
            fd.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(72, 184, 208, 80))
            fd.ellipse([x - 8, y - 8, x + 8, y + 8], outline=(72, 184, 208, 36), width=1)
    img.alpha_composite(flow)

    d = ImageDraw.Draw(img)
    cx = W // 2

    # 顶部品牌行：图标 + 书名，整体居中
    f_brand = font(F_BOLD, L["brand_size"])
    bw, bh = text_w(d, "AI 通关手册", f_brand)
    icon = L["icon"]
    total = icon * 2 + 16 + bw
    bx = cx - total // 2
    node_icon(img, bx + icon, L["brand_y"] + icon, icon)
    d = ImageDraw.Draw(img)
    d.text((bx + icon * 2 + 16, L["brand_y"] + icon - bh / 2 - 2),
           "AI 通关手册", font=f_brand, fill=WHITE)

    # 主标题（居中）
    f_title = font(F_BOLD, L["title"])
    tw, th = text_w(d, "从 0 到 1 学透 AI", f_title)
    d.text((cx - tw // 2, L["title_y"]), "从 0 到 1 学透 AI", font=f_title, fill=WHITE)

    # 副标题（居中，灰色）
    f_sub = font(F_MID, L["sub"])
    sub = "原理讲透・工具会用・动手能做・边界清楚"
    sw, sh = text_w(d, sub, f_sub)
    d.text((cx - sw // 2, L["sub_y"]), sub, font=f_sub, fill=GREY)

    # 标签行（整体居中）
    f_tag = font(F_MID, L["tag"])
    widths = []
    for t in TAGS:
        tw2, th2 = text_w(d, t, f_tag)
        widths.append(tw2 + 32)
    gap = 10
    total_w = sum(widths) + gap * (len(TAGS) - 1)
    tx = cx - total_w // 2
    ty = L["tags_y"]
    for t, cw in zip(TAGS, widths):
        _, th2 = text_w(d, t, f_tag)
        ch = th2 + 16
        layer = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        ImageDraw.Draw(layer).rounded_rectangle(
            [0, 0, cw - 1, ch - 1], radius=8,
            fill=(72, 184, 208, 28), outline=(72, 184, 208, 96), width=1)
        img.alpha_composite(layer, (tx, ty))
        d = ImageDraw.Draw(img)
        d.text((tx + 16, ty + 8 - 3), t, font=f_tag, fill=(198, 226, 238))
        tx += cw + gap

    # 最弱层级：域名（居中）
    f_dom = font(F_MONO, L["dom"])
    dw, dh = text_w(d, "ai-playbook-nfg.pages.dev", f_dom)
    d.text((cx - dw // 2, L["dom_y"]), "ai-playbook-nfg.pages.dev",
           font=f_dom, fill=GREY_DIM)

    # 8px 圆角
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, W - 1, H - 1],
                                           radius=RADIUS, fill=255)
    img.putalpha(mask)
    img.save(path, "PNG", optimize=True)
    print("saved", os.path.basename(path), W, "x", H,
          os.path.getsize(path), "bytes")


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "docs", "public")

# 1200x630 —— 社交卡片
draw_cover(os.path.join(PUB, "og-image.png"), 1200, 630, dict(
    icon=30, brand_size=30, brand_y=96,
    title=82, title_y=196,
    sub=26, sub_y=304,
    tag=19, tags_y=382,
    dom=21, dom_y=522))

# 1500x500 —— GitHub 横幅（3:1）
draw_cover(os.path.join(PUB, "banner.png"), 1500, 500, dict(
    icon=26, brand_size=26, brand_y=64,
    title=70, title_y=150,
    sub=23, sub_y=238,
    tag=18, tags_y=296,
    dom=19, dom_y=420))
