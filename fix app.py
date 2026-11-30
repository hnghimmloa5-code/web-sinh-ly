import os, re

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")
app_path = os.path.join(WEB_DIR, "app.js")
lines = open(app_path, "r", encoding="utf-8").readlines()

# Xóa dòng 331 nếu chỉ chứa dấu '}' thừa
if len(lines) >= 331 and lines[330].strip() == "}":
    lines.pop(330)

txt = "".join(lines)
open(app_path, "w", encoding="utf-8").write(txt)

# Cập nhật ?v=3 trong index.html
html_path = os.path.join(WEB_DIR, "index.html")
html = open(html_path, "r", encoding="utf-8").read()
html = re.sub(r'src="app\.js(\?v=\d+)?"', 'src="app.js?v=3"', html)
open(html_path, "w", encoding="utf-8").write(html)

print(f"✅ Đã xóa dấu '}}' thừa ở dòng 331! Tổng '{{' = {txt.count('{')}, '}}' = {txt.count('}')} | Đã cập nhật ?v=3!")
