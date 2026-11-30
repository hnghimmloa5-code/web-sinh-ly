import os

sim_path = os.path.join("SinhLyWebApp", "SinhLyWebApp", "sim3d.js")
lines = open(sim_path, "r", encoding="utf-8").readlines()

# In ra 5 dòng quanh dòng 336 và sửa chuẩn cú pháp không dùng ngoặc vuông
for idx in range(333, min(len(lines), 339)):
    print(f"{idx+1}: {repr(lines.pop(idx) if False else lines.__getitem__(idx))}")

fixed = []
for i, ln in enumerate(lines, 1):
    if i == 335:
        fixed.append("    const list = Object.getOwnPropertyDescriptor(LIBRARY, currentCode)?.value || LIBRARY.TIM_MACH;\n")
    elif i == 336:
        fixed.append("    const model = list.at(subIdx) || list.at(0);\n")
    else:
        fixed.append(ln)

open(sim_path, "w", encoding="utf-8").writelines(fixed)
print("✅ Đã vá sạch dòng 335-336 của sim3d.js!")
