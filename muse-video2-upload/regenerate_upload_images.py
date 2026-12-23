import os, shutil, json
from pathlib import Path
from PIL import Image

# このスクリプトは quartz/muse-video2-upload/ に置く前提（別の環境でもそのまま動く）
REPO_ROOT = Path(__file__).resolve().parent.parent
SRC = str(REPO_ROOT / "content")
DST = str(Path(__file__).resolve().parent)

MAPPING = {
    "clip1": [
        (1, "樋口（パーカー）.jpg", "clip1_image1_higuchi.jpg"),
        (2, "白鳥.png", "clip1_image2_shiratori.png"),
        (3, "蛯沢.jpg", "clip1_image3_ebisawa.jpg"),
    ],
    "clip2": [
        (1, "樋口（パーカー）.jpg", "clip2_image1_higuchi.jpg"),
        (2, "伊藤.png", "clip2_image2_ito.png"),
        (3, "もっさん（完全体） 1.png", "clip2_image3_mossan_present.png"),
        (4, "柴崎.png", "clip2_image4_shibazaki.png"),
        (5, "KOMATU.png", "clip2_image5_komatsu.png"),
        (6, "館山.png", "clip2_image6_tateyama.png"),
        (7, "猛者の梶原（もっさん）.png", "clip2_image7_mossan_prime.png"),
    ],
    "clip3": [
        (1, "樋口（パーカー）.jpg", "clip3_image1_higuchi.jpg"),
        (2, "栗田（菅田将暉）.png", "clip3_image2_kurita.png"),
        (3, "伊藤.png", "clip3_image3_ito.png"),
    ],
    "clip5": [
        (1, "白鳥.png", "clip5_image1_shiratori.png"),
    ],
}

manifest = []
for clip, items in MAPPING.items():
    os.makedirs(os.path.join(DST, clip), exist_ok=True)
    for num, src_name, out_name in items:
        src = os.path.join(SRC, src_name)
        dst = os.path.join(DST, clip, out_name)
        assert os.path.exists(src), f"MISSING SOURCE: {src_name}"
        shutil.copyfile(src, dst)
        im = Image.open(dst)
        im.load()
        manifest.append({
            "clip": clip,
            "image_tag": f"@Image{num}",
            "source_file": src_name,
            "upload_file": out_name,
            "width": im.size[0],
            "height": im.size[1],
            "bytes": os.path.getsize(dst),
            "format": im.format,
        })
        print(f"OK {clip}/{out_name}  {im.size[0]}x{im.size[1]}  {im.format}")

with open(os.path.join(DST, "manifest.json"), "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2)

print(f"DONE {len(manifest)} files -> {DST}")
