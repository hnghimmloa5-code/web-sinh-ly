import os, itertools

sim_path = os.path.join("SinhLyWebApp", "SinhLyWebApp", "sim3d.js")
lines = open(sim_path, "r", encoding="utf-8").readlines()

target = next(itertools.islice(lines, 336, 337), "")
print("Dong 337 cu:", repr(target))

new_lines = [
    ("    const model = list.at(subIdx) || list.at(0);\n" if i == 337 else l)
    for i, l in enumerate(lines, 1)
]
open(sim_path, "w", encoding="utf-8").writelines(new_lines)
print("✅ Đã sửa xong dòng 337 của sim3d.js!")
