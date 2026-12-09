"""Gera os ícones do launcher Android a partir de icon.png."""
import os, shutil
from PIL import Image

res = "android/app/src/main/res"
src = Image.open("icon.png").convert("RGB")
sizes = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}

# remove ícones adaptativos padrão do template para usar os PNGs abaixo
shutil.rmtree(os.path.join(res, "mipmap-anydpi-v26"), ignore_errors=True)

for d, px in sizes.items():
    folder = os.path.join(res, f"mipmap-{d}")
    os.makedirs(folder, exist_ok=True)
    img = src.resize((px, px), Image.LANCZOS)
    for name in ("ic_launcher.png", "ic_launcher_round.png", "ic_launcher_foreground.png"):
        img.save(os.path.join(folder, name))
print("Ícones gerados.")
