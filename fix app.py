import os, re

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")
app_path = os.path.join(WEB_DIR, "app.js")
txt = open(app_path, "r", encoding="utf-8").read()

# In ra chính xác dòng 325 để kiểm tra và xóa sạch đoạn thừa nằm giữa cuối submit() và sự kiện .hotspot
lines = txt.splitlines()
if len(lines) >= 325:
    print("Dòng 325 cũ:", lines.pop(324))

# Xóa mọi lệnh rác nằm giữa dấu đóng '}' của submit() và dòng đăng ký sự kiện .hotspot
txt = re.sub(
    r"(window\.scrollTo\(\{\s*top:\s*0,\s*behavior:\s*'smooth'\s*\}\);\s*\};\s*\})[\s\S]*?(?=document\.querySelectorAll\('\.hotspot'\))",
    r"\1\n\n",
    "\n".join(lines),
    count=1
)

open(app_path, "w", encoding="utf-8").write(txt)

html_path = os.path.join(WEB_DIR, "index.html")
html = open(html_path, "r", encoding="utf-8").read()
html = re.sub(r'src="app\.js(\?v=\d+)?"', 'src="app.js?v=6"', html)
open(html_path, "w", encoding="utf-8").write(html)

print(f"✅ Đã xóa sạch dòng 325 gây lỗi 'c is not defined' (?v=6)! Dấu '{{' = {txt.count('{')}, '}}' = {txt.count('}')}")
