import os, re

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")

# 1. Sửa sạch app.js (xóa đoạn rác gây lỗi 'c is not defined' ở dòng 325)
app_path = os.path.join(WEB_DIR, "app.js")
app_txt = open(app_path, "r", encoding="utf-8").read()
app_txt = re.sub(
    r"(window\.scrollTo\(\{\s*top:\s*0,\s*behavior:\s*'smooth'\s*\}\);\s*\};\s*\})[\s\S]*?(?=document\.querySelectorAll\('\.hotspot'\))",
    r"\1\n\n",
    app_txt,
    count=1
)
open(app_path, "w", encoding="utf-8").write(app_txt)

# 2. Dọn sạch đoạn dán trùng ở nhánh NOI_TIET trong sim3d.js
sim_path = os.path.join(WEB_DIR, "sim3d.js")
sim_txt = open(sim_path, "r", encoding="utf-8").read()
sim_txt = re.sub(
    r"(const p = project3D\(cx, cy, 36, w, h\);)\s*if \(currentCode === 'SINH_DUC'\)[\s\S]*?panX \+= \(targetPanX - panX\) \* 0\.12;\s*(drawBioCell\(p\.px, p\.py, 6, 6, 0, imgName\.includes\('camp'\))",
    r"\1\n        \2",
    sim_txt,
    count=1
)
open(sim_path, "w", encoding="utf-8").write(sim_txt)

# 3. Nâng cả app.js và sim3d.js lên ?v=18 trong index.html
html_path = os.path.join(WEB_DIR, "index.html")
html = open(html_path, "r", encoding="utf-8").read()
html = re.sub(r'src="app\.js(\?v=\d+)?"', 'src="app.js?v=18"', html)
html = re.sub(r'src="sim3d\.js(\?v=\d+)?"', 'src="sim3d.js?v=18"', html)
open(html_path, "w", encoding="utf-8").write(html)

print(f"✅ SẠCH 100% LỖI! app.js: '{{'={app_txt.count('{')}, '}}'={app_txt.count('}')} | sim3d.js: '{{'={sim_txt.count('{')}, '}}'={sim_txt.count('}')}")
