from pathlib import Path
import shutil
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont


ROOT = Path(r"D:\文档\简历")
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)

SRC = {
    "lion_1": Path(r"C:\Users\刘鑫宇\Desktop\作业\作品\舞狮1.jpg"),
    "lion_2": Path(r"C:\Users\刘鑫宇\Desktop\作业\作品\舞狮2.jpg"),
    "elden_ring": Path(r"C:\Users\刘鑫宇\Desktop\作业\作品\ELDEN  RING.jpg"),
    "dark_souls": Path(r"C:\Users\刘鑫宇\Desktop\作业\作品\黑暗之魂.jpg"),
    "book_1": Path(r"C:\Users\刘鑫宇\Desktop\作业\id\（定）jpg\效果展示图\整体效果图\效果图1.jpg"),
    "book_5": Path(r"C:\Users\刘鑫宇\Desktop\作业\id\（定）jpg\效果展示图\整体效果图\效果图5.jpg"),
    "book_8": Path(r"C:\Users\刘鑫宇\Desktop\作业\id\（定）jpg\效果展示图\整体效果图\效果图8.jpg"),
    "pop_poster": Path(r"C:\Users\刘鑫宇\Desktop\作业\作品\POP.jpg"),
    "spirited_poster": Path(r"D:\电脑管家迁移文件\微信聊天记录搬家\xwechat_files\wxid_s0uoqrmlfgad22_9acb\temp\RWTemp\2026-06\69cef447f17f7496bce86bb7c0ae780b\4a2a13265b6d254aa36a2607205b136c.jpg"),
    "lion_final_1": Path(r"D:\电脑管家迁移文件\微信聊天记录搬家\xwechat_files\wxid_s0uoqrmlfgad22_9acb\temp\RWTemp\2026-06\69cef447f17f7496bce86bb7c0ae780b\7ac16613fe327e49a26e1d20cb6f1aa1.jpg"),
    "lion_final_2": Path(r"D:\电脑管家迁移文件\微信聊天记录搬家\xwechat_files\wxid_s0uoqrmlfgad22_9acb\temp\RWTemp\2026-06\69cef447f17f7496bce86bb7c0ae780b\73cac1b9add1c6f5acd56f8ab0c06381.jpg"),
    "spirited_poster_v2": Path(r"D:\电脑管家迁移文件\微信聊天记录搬家\xwechat_files\wxid_s0uoqrmlfgad22_9acb\temp\RWTemp\2026-06\69cef447f17f7496bce86bb7c0ae780b\94bd12e81ed98b22d6275a0ff0f52f37.jpg"),
    "pop_poster_v2": Path(r"D:\电脑管家迁移文件\微信聊天记录搬家\xwechat_files\wxid_s0uoqrmlfgad22_9acb\temp\RWTemp\2026-06\69cef447f17f7496bce86bb7c0ae780b\258c421dadc2fe592aa4a388f0aed22a.jpg"),
}

OUT = {
    "lion_1": ASSETS / "lion-dance-original-01.jpg",
    "lion_2": ASSETS / "lion-dance-original-02.jpg",
    "elden_ring": ASSETS / "elden-ring-illustration.jpg",
    "dark_souls": ASSETS / "dark-souls-illustration.jpg",
    "book_1": ASSETS / "book-design-01.jpg",
    "book_5": ASSETS / "book-design-02.jpg",
    "book_8": ASSETS / "book-design-03.jpg",
    "pop_poster": ASSETS / "pop-art-scenery-poster.jpg",
    "spirited_poster": ASSETS / "spirited-away-poster.jpg",
    "lion_final_1": ASSETS / "lion-dance-poster-final-01.jpg",
    "lion_final_2": ASSETS / "lion-dance-poster-final-02.jpg",
    "spirited_poster_v2": ASSETS / "spirited-away-poster-v2.jpg",
    "pop_poster_v2": ASSETS / "pop-art-scenery-poster-v2.jpg",
}


def font(path, size):
    return ImageFont.truetype(str(path), size)


FONT_BOLD = Path(r"C:\Windows\Fonts\msyhbd.ttc")
FONT_REG = Path(r"C:\Windows\Fonts\msyh.ttc")
FONT_KAI = Path(r"C:\Windows\Fonts\simkai.ttf")


def cover_resize(img, size):
    target_w, target_h = size
    ratio = max(target_w / img.width, target_h / img.height)
    resized = img.resize((int(img.width * ratio), int(img.height * ratio)), Image.Resampling.LANCZOS)
    left = (resized.width - target_w) // 2
    top = (resized.height - target_h) // 2
    return resized.crop((left, top, left + target_w, top + target_h))


def contain_resize(img, size):
    target_w, target_h = size
    ratio = min(target_w / img.width, target_h / img.height)
    resized = img.resize((int(img.width * ratio), int(img.height * ratio)), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", size, (244, 244, 239))
    canvas.paste(resized, ((target_w - resized.width) // 2, (target_h - resized.height) // 2))
    return canvas


def enhance_source(path):
    img = Image.open(path).convert("RGB")
    img = ImageEnhance.Contrast(img).enhance(1.14)
    img = ImageEnhance.Sharpness(img).enhance(1.18)
    return img


def draw_wrapped(draw, text, xy, font_obj, fill, max_width, line_gap=10):
    x, y = xy
    line = ""
    for char in text:
        test = line + char
        if draw.textbbox((0, 0), test, font=font_obj)[2] <= max_width:
            line = test
        else:
            draw.text((x, y), line, font=font_obj, fill=fill)
            y += font_obj.size + line_gap
            line = char
    if line:
        draw.text((x, y), line, font=font_obj, fill=fill)
    return y


def poster_one():
    W, H = 1240, 1754
    bg = (242, 242, 236)
    ink = (18, 18, 18)
    red = (145, 25, 22)
    gray = (112, 108, 104)
    img = enhance_source(SRC["lion_1"])
    art = cover_resize(img, (1040, 720))
    art = ImageEnhance.Color(art).enhance(0.9)

    canvas = Image.new("RGB", (W, H), bg)
    draw = ImageDraw.Draw(canvas)

    for x in range(86, W, 118):
        draw.line((x, 0, x, H), fill=(222, 222, 214), width=1)
    draw.rectangle((0, 0, W, 118), fill=bg)
    draw.text((76, 42), "LION DANCE / POSTER SYSTEM", font=font(FONT_BOLD, 34), fill=gray)
    draw.text((76, 88), "VISUAL COMMUNICATION 2025", font=font(FONT_REG, 20), fill=gray)
    draw.rectangle((940, 34, 1164, 92), outline=red, width=4)
    draw.text((966, 44), "刘鑫宇", font=font(FONT_BOLD, 30), fill=red)

    canvas.paste(art, (100, 164))
    draw.rectangle((98, 162, 1142, 886), outline=ink, width=3)
    draw.rectangle((96, 862, 1144, 934), fill=red)
    draw.text((128, 876), "舞狮起源于三国时期 / 盛行于南北朝 / 至今已有一千多年历史", font=font(FONT_BOLD, 30), fill=(244, 244, 239))

    draw.text((92, 1024), "舞", font=font(FONT_KAI, 220), fill=ink)
    draw.text((408, 1024), "狮", font=font(FONT_KAI, 220), fill=ink)
    draw.text((790, 1020), "2025", font=font(FONT_BOLD, 96), fill=gray)
    draw.text((790, 1122), "06.02", font=font(FONT_BOLD, 96), fill=gray)

    draw.line((96, 1286, 1144, 1286), fill=ink, width=3)
    draw.text((100, 1324), "项目说明", font=font(FONT_BOLD, 36), fill=red)
    body = "以传统舞狮为主题，通过水墨肌理、红黑灰色彩和强对比字体建立民俗文化的视觉识别。优化版强化海报信息层级，使图像更适合在作品集中作为系列视觉展示。"
    draw_wrapped(draw, body, (100, 1390), font(FONT_REG, 29), ink, 790, 16)
    draw.rectangle((982, 1360, 1118, 1496), outline=red, width=5)
    draw.text((1012, 1386), "国", font=font(FONT_KAI, 44), fill=red)
    draw.text((1012, 1440), "粹", font=font(FONT_KAI, 44), fill=red)
    draw.text((100, 1638), "POSTER 01     CULTURE / INK / FESTIVAL / GRAPHIC SYSTEM", font=font(FONT_BOLD, 24), fill=gray)
    canvas.save(ASSETS / "lion-dance-poster-optimized-01.jpg", quality=94)


def poster_two():
    W, H = 1240, 1754
    bg = (174, 171, 164)
    ink = (24, 24, 23)
    red = (103, 12, 10)
    white = (242, 242, 236)
    img = enhance_source(SRC["lion_2"])
    art = cover_resize(img, (760, 1110))

    canvas = Image.new("RGB", (W, H), bg)
    draw = ImageDraw.Draw(canvas)
    draw.rectangle((0, 0, 214, H), fill=ink)
    draw.text((54, 56), "舞\n狮", font=font(FONT_KAI, 120), fill=white, spacing=2)
    draw.text((52, 382), "LION\nDANCE", font=font(FONT_BOLD, 42), fill=(118, 118, 112), spacing=10)

    canvas.paste(art, (316, 190))
    draw.rectangle((312, 186, 1080, 1304), outline=white, width=5)
    draw.rectangle((312, 186, 1080, 1304), outline=ink, width=2)

    draw.rectangle((1020, 276, 1168, 1030), fill=red)
    draw.text((1050, 316), "民\n俗\n图\n像\n研\n究", font=font(FONT_BOLD, 42), fill=white, spacing=10)
    draw.rectangle((100, 1360, 1034, 1518), fill=bg, outline=ink, width=3)
    draw.text((128, 1390), "2025  06.02", font=font(FONT_BOLD, 70), fill=red)
    draw.text((128, 1480), "传统舞狮海报视觉优化 / 刘鑫宇", font=font(FONT_BOLD, 32), fill=ink)

    body = "保留原海报的竖向构图与水墨张力，加入展览海报式信息栏、侧向标题与更稳定的网格边界，形成更完整的系列化展示。"
    draw_wrapped(draw, body, (248, 1562), font(FONT_REG, 29), ink, 790, 14)
    draw.text((1040, 1560), "02", font=font(FONT_BOLD, 118), fill=red)
    canvas.save(ASSETS / "lion-dance-poster-optimized-02.jpg", quality=94)


def make_thumbs():
    for key, src in SRC.items():
        if src.exists():
            shutil.copy2(src, OUT[key])

    for key, out in OUT.items():
        img = Image.open(out).convert("RGB")
        thumb = contain_resize(img, (1200, 800))
        thumb.save(ASSETS / f"{out.stem}-thumb.jpg", quality=90)


if __name__ == "__main__":
    make_thumbs()
    poster_one()
    poster_two()
    print("assets-ready")
