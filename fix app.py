import os, re

sim_path = os.path.join("SinhLyWebApp", "SinhLyWebApp", "sim3d.js")
txt = open(sim_path, "r", encoding="utf-8").read()

# 1. Cắt sạch mọi đoạn dán trùng từ "phases: [\n        phases: [" cho tới trước "name: \"2. Tế bào viền"
txt = re.sub(
    r'phases:\s*\[\s*phases:\s*\[[\s\S]*?(?=name:\s*"2\. Tế bào viền dạ dày)',
    '',
    txt
)

# 2. Cắt sạch đoạn dán trùng ở mục SINH_DUC
txt = re.sub(
    r'\{ name: "Pha 3: Feedback âm của T3/T4 tự do"[\s\S]*?SINH_DUC:\s*\[',
    '{ name: "Pha 3: Feedback âm Testosterone & Inhibin", x: 82, y: 50, zoom: 1.8, desc: "<strong>Điều hòa ngược:</strong> Testosterone ức chế GnRH/LH; Inhibin từ tế bào Sertoli ức chế chọn lọc FSH tuyến yên." }\n        ]\n      },',
    txt
)

open(sim_path, "w", encoding="utf-8").write(txt)
print(f"Dau '{{' = {txt.count('{')}, '}}' = {txt.count('}')} -> {'CHUAN 100%!' if txt.count('{') == txt.count('}') else 'Con lech: ' + str(txt.count('}') - txt.count('{'))}")
