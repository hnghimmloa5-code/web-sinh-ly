import os, urllib.request

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")
three_path = os.path.join(WEB_DIR, "three.min.js")

url = "https://githubusercontent.com"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req, timeout=20) as r, open(three_path, "wb") as f:
    f.write(r.read())

size = os.path.getsize(three_path)
print(f"✅ Đã tải file three.min.js thật từ GitHub: {size} bytes (~{size//1024} KB)")
