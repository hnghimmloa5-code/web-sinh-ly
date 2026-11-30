import os

sim_path = os.path.join("SinhLyWebApp", "SinhLyWebApp", "sim3d.js")
lines = open(sim_path, "r", encoding="utf-8").readlines()

# In ra và sửa dòng 337 bị lỗi cú pháp
if len(lines) >= 337:
    print("Dong 337 cu:", repr(lines[336]))
    lines[336] = "    const model = list[subIdx] || list.at(0);\n"

open(sim_path, "w", encoding="utf-8").writelines(lines)
print("✅ Đã sửa xong dòng 337 của sim3d.js!")
