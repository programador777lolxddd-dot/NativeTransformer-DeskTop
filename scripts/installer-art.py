from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

icons = Path("src-tauri/icons")
icons.mkdir(parents=True, exist_ok=True)
logo = Image.open("logo.png").convert("RGBA")
logo.resize((512, 512), Image.Resampling.LANCZOS).save("logo.png")

def artwork(size, filename, mark_size, pos):
    im = Image.new("RGB", size, "#171022")
    d = ImageDraw.Draw(im)
    w, h = size
    for y in range(h):
        t = y / max(h-1, 1)
        d.line((0,y,w,y), fill=(int(24+28*t),int(16+8*t),int(40+40*t)))
    mark = logo.resize((mark_size,mark_size), Image.Resampling.LANCZOS)
    im.paste(mark, pos, mark)
    d.rectangle((0,h-4,w,h), fill="#a78bfa")
    im.save(icons / filename)

artwork((150,57), "installer-header.bmp", 45, (99,5))
artwork((164,314), "installer-sidebar.bmp", 100, (32,95))
