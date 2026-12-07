import os, shutil
from PIL import Image
res = "android/app/src/main/res"
shutil.rmtree(os.path.join(res, "mipmap-anydpi-v26"), ignore_errors=True)
sizes = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
src = Image.open("icon.png").convert("RGBA")
for name, px in sizes.items():
    d = os.path.join(res, "mipmap-" + name)
    os.makedirs(d, exist_ok=True)
    im = src.resize((px, px), Image.LANCZOS)
    for f in ("ic_launcher.png", "ic_launcher_round.png", "ic_launcher_foreground.png"):
        im.save(os.path.join(d, f))
print("icons done")
