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

# WiX v3 standard UI bitmap dimensions.
artwork((493,58), "wix-banner.bmp", 48, (435,5))
artwork((493,312), "wix-dialog.bmp", 100, (32,95))
# Keep the dialog text area light for native WiX text contrast.
p = icons / "wix-dialog.bmp"
im = Image.open(p).convert("RGB")
ImageDraw.Draw(im).rectangle((164,0,492,311), fill="#ffffff")
im.save(p)
