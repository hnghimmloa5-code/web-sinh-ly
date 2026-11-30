import os

sim_path = os.path.join("SinhLyWebApp", "SinhLyWebApp", "sim3d.js")
txt = open(sim_path, "r", encoding="utf-8").read()

# Tìm và xóa dấu '}' cuối cùng bị dư
idx = txt.rfind("}")
if idx != -1:
    txt = txt[:idx] + txt[idx+1:]

open(sim_path, "w", encoding="utf-8").write(txt)
print(f"✅ sim3d.js: '{{' = {txt.count('{')}, '}}' = {txt.count('}')} -> {'CHUAN 100%!' if txt.count('{') == txt.count('}') else 'LECH'}")
