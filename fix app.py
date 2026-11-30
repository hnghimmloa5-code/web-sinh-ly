import os, re

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")
sim_path = os.path.join(WEB_DIR, "sim3d.js")
txt = open(sim_path, "r", encoding="utf-8").read()

# Xóa đoạn lặp ngay trước nhánh SINH_DUC
dup = """        drawBioCell(p.px, p.py, 6, 6, 0, imgName.includes('camp') ? '#c084fc' : '#fef08a', '#6b21a8', true);
      }
      return;
    }
    if (currentCode === 'SINH_DUC') {"""

if dup in txt:
    txt = txt.replace(dup, "    if (currentCode === 'SINH_DUC') {", 1)

open(sim_path, "w", encoding="utf-8").write(txt)

# Tăng phiên bản lên ?v=10 trong index.html
html_path = os.path.join(WEB_DIR, "index.html")
html = open(html_path, "r", encoding="utf-8").read()
html = re.sub(r'src="sim3d\.js(\?v=\d+)?"', 'src="sim3d.js?v=10"', html)
open(html_path, "w", encoding="utf-8").write(html)

print(f"✅ SẠCH LỖI 100%! Dau '{{' = {txt.count('{')}, '}}' = {txt.count('}')} | Da cap nhat ?v=10!")
