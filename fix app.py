import os, re

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")
app_path = os.path.join(WEB_DIR, "app.js")
txt = open(app_path, "r", encoding="utf-8").read()

lines = txt.splitlines()
for i in range(max(0, 315), min(len(lines), 335)):
    print(f"{i+1}: {lines.__getitem__(i)}")

# Khắc phục triệt để đoạn từ cuối submit() tới đầu sự kiện .hotspot
txt = re.sub(
    r"(window\.scrollTo\(\{\s*top:\s*0,\s*behavior:\s*'smooth'\s*\}\);\s*\};)[\s\S]*?(?=document\.querySelectorAll\('\.hotspot'\))",
    r"\1\n}\n\n",
    txt,
    count=1
)

open(app_path, "w", encoding="utf-8").write(txt)

html_path = os.path.join(WEB_DIR, "index.html")
html = open(html_path, "r", encoding="utf-8").read()
html = re.sub(r'src="app\.js(\?v=\d+)?"', 'src="app.js?v=5"', html)
open(html_path, "w", encoding="utf-8").write(html)

print(f"✅ Đã vá sạch dòng 325 trong app.js (?v=5)! Dấu '{{' = {txt.count('{')}, '}}' = {txt.count('}')}")
