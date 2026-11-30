import os, re, urllib.request

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")
three_local = os.path.join(WEB_DIR, "three.min.js")

urls = [
    "https://unpkg.com",
    "https://jsdelivr.net",
    "https://cloudflare.com"
]

for u in urls:
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=15) as r, open(three_local, "wb") as f:
            f.write(r.read())
        print(f"✅ Tải thành công từ {u}: {os.path.getsize(three_local)} bytes")
        break
    except Exception as e:
        print(f"Thử {u} không được ({e}), chuyển nguồn...")

html_path = os.path.join(WEB_DIR, "index.html")
html = open(html_path, "r", encoding="utf-8").read()
html = re.sub(r'<script[^>]*three(\.min)?\.js[^>]*></script>', '<script src="three.min.js?v=1"></script>', html)
html = html.replace('<script src="https://cloudflare.com"></script>', '<script src="three.min.js?v=1"></script>')
if "three.min.js" not in html:
    html = html.replace("</head>", '  <script src="three.min.js?v=1"></script>\n</head>')

open(html_path, "w", encoding="utf-8").write(html)
print("✅ Đã gắn three.min.js vào index.html thành công!")
