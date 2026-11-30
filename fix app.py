import os

html_path = os.path.join("SinhLyWebApp", "SinhLyWebApp", "index.html")
html = open(html_path, "r", encoding="utf-8").read()
html = html.replace("sim3d.js?v=2", "sim3d.js?v=3").replace('src="sim3d.js"', 'src="sim3d.js?v=3"')
open(html_path, "w", encoding="utf-8").write(html)
print("✅ Đã nâng cấp phiên bản sim3d.js lên ?v=3 trong index.html!")
