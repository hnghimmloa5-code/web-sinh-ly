import os

sim_path = os.path.join("SinhLyWebApp", "SinhLyWebApp", "sim3d.js")
txt = open(sim_path, "r", encoding="utf-8").read()

# Xóa 1 dấu '}' bị dư ngay trước nhánh "// 4. MÔ HÌNH ĐỘNG"
txt = txt.replace("      });\n    }\n    // 4. MÔ HÌNH ĐỘNG", "      });\n    // 4. MÔ HÌNH ĐỘNG", 1)

open(sim_path, "w", encoding="utf-8").write(txt)
print(f"✅ sim3d.js: '{{' = {txt.count('{')}, '}}' = {txt.count('}')} -> {'CHUAN 100%!' if txt.count('{') == txt.count('}') else 'Con lech: ' + str(txt.count('}') - txt.count('{'))}")
