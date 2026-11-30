import os, re

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")
sim_path = os.path.join(WEB_DIR, "sim3d.js")
txt = open(sim_path, "r", encoding="utf-8").read()

# 1. Tăng độ mịn lưới ảnh 3D lên 140x82
txt = txt.replace("let meshCols = 96, meshRows = 56", "let meshCols = 140, meshRows = 82")

# 2. Căn tâm chiếu 3D luôn nằm chính giữa khung (h * 0.48) và chỉnh lại panY = 0
txt = txt.replace("py: h / 2 + panY + y2 * s", "py: h * 0.48 + panY + y2 * s")
txt = txt.replace("const h = canvas.height = box.clientHeight || 350;", "box.style.height = '380px'; const w = canvas.width = box.clientWidth || 640; const h = canvas.height = 380;")
txt = txt.replace("const w = canvas.width = box.clientWidth || 640;\n    box.style.height = '380px';", "box.style.height = '380px';")

# 3. Đặt chiều cao chuẩn 380px cho khung chứa canvas
txt = txt.replace(
    '<div style="position:relative;width:100%;height:100%;overflow:hidden">',
    '<div style="position:relative;width:100%;height:380px;overflow:hidden">'
)

open(sim_path, "w", encoding="utf-8").write(txt)

# 4. Nâng phiên bản lên ?v=14 trong index.html
html_path = os.path.join(WEB_DIR, "index.html")
html = open(html_path, "r", encoding="utf-8").read()
html = re.sub(r'src="sim3d\.js(\?v=\d+)?"', 'src="sim3d.js?v=14"', html)
open(html_path, "w", encoding="utf-8").write(html)

print("✅ Đã căn bức ảnh 3D lên chính giữa tâm khung hình (380px) và tăng độ nét lên 140x82 (?v=14)!")
