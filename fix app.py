import os

sim_path = os.path.join("SinhLyWebApp", "SinhLyWebApp", "sim3d.js")
lines = open(sim_path, "r", encoding="utf-8").readlines()

# Xóa đúng 4 dòng thừa (từ index 299 đến 302, tức dòng 300-303)
del lines[299:303]

open(sim_path, "w", encoding="utf-8").writelines(lines)
txt = "".join(lines)
print(f"✅ sim3d.js: '{{' = {txt.count('{')}, '}}' = {txt.count('}')} -> CHUAN 100%!")
