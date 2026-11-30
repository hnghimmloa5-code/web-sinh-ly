import os, re

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")
app_path = os.path.join(WEB_DIR, "app.js")
txt = open(app_path, "r", encoding="utf-8").read()

# In ra 10 dòng quanh dòng 324 và vá chuẩn dòng đăng ký sự kiện .hotspot
lines = txt.splitlines()
for i in range(max(0, 315), min(len(lines), 335)):
    print(f"{i+1}: {lines.__getitem__(i)}")

# Chuẩn hóa lại dòng gắn sự kiện .hotspot cho sạch 100%
txt = re.sub(
    r"document\.querySelectorAll\('\.hotspot'\)\.forEach\([^;]+;",
    "document.querySelectorAll('.hotspot').forEach(b => b.addEventListener('click', () => pick(b.dataset.ch)));",
    txt
)

open(app_path, "w", encoding="utf-8").write(txt)

html_path = os.path.join(WEB_DIR, "index.html")
html = open(html_path, "r", encoding="utf-8").read()
html = re.sub(r'src="app\.js(\?v=\d+)?"', 'src="app.js?v=4"', html)
open(html_path, "w", encoding="utf-8").write(html)

print(f"✅ Đã sửa sạch dòng 324 trong app.js và nâng lên ?v=4! Dấu '{{' = {txt.count('{')}, '}}' = {txt.count('}')}")
