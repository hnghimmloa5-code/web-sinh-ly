import os, itertools

sim_path = os.path.join("SinhLyWebApp", "SinhLyWebApp", "sim3d.js")
lines = open(sim_path, "r", encoding="utf-8").readlines()

for idx in range(333, min(len(lines), 340)):
    print(f"{idx+1}: {repr(lines[idx])}")

new_lines = [
    ("    const list = LIBRARY[currentCode] || LIBRARY.TIM_MACH;\n" if i == 336 else l)
    for i, l in enumerate(lines, 1)
]
open(sim_path, "w", encoding="utf-8").writelines(new_lines)
print("✅ Đã sửa xong dòng 336!")
