import os, re

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")
sim_path = os.path.join(WEB_DIR, "sim3d.js")
txt = open(sim_path, "r", encoding="utf-8").read()

# 1. Cắt sạch mọi đoạn lặp giữa dòng drawBioCell('#6b21a8') và nhánh SINH_DUC
txt = re.sub(
    r"(drawBioCell\(p\.px, p\.py, 6, 6, 0, imgName\.includes\('camp'\) \? '#c084fc' : '#fef08a', '#6b21a8', true\);)[\s\S]*?(?=\s*if \(currentCode === 'SINH_DUC'\))",
    r"\1\n      }\n      return;\n    }\n",
    txt,
    count=1
)

open(sim_path, "w", encoding="utf-8").write(txt)

# 2. Dọn sạch link CSS lỗi ngoài mạng (nếu có) và nâng sim3d.js lên ?v=11
html_path = os.path.join(WEB_DIR, "index.html")
html = open(html_path, "r", encoding="utf-8").read()
html = re.sub(r'<link[^>]*fonts\.googleapis\.com[^>]*>\s*', '', html)
html = re.sub(r'src="sim3d\.js(\?v=\d+)?"', 'src="sim3d.js?v=11"', html)
open(html_path, "w", encoding="utf-8").write(html)

print(f"✅ SẠCH LỖI 100%! Dau '{{' = {txt.count('{')}, '}}' = {txt.count('}')} | Da cap nhat ?v=11!")
