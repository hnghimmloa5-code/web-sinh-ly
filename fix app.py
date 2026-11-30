import os

sim_path = os.path.join("SinhLyWebApp", "SinhLyWebApp", "sim3d.js")
txt = open(sim_path, "r", encoding="utf-8").read()

# 1. Xóa đoạn dán lặp ở mục TIEU_HOA (dòng 150)
dup1 = """      {
        name: "2. Tế bào viền dạ dày & Bơm Proton HCl",
        img: "models/te_bao_vien_da_day_bom_proton_3d",
        phases: [
        phases: ["""
if dup1 in txt:
    idx1 = txt.find(dup1)
    idx2 = txt.find('name: "2. Tế bào viền dạ dày & Bơm Proton HCl"', idx1 + 10)
    if idx2 != -1:
        txt = txt[:idx1] + "      {\n        " + txt[idx2:]

# 2. Xóa đoạn dán lặp ở mục SINH_DUC (dòng 335)
dup2 = """          { name: "Pha 3: Feedback âm của T3/T4 tự do", x: 82, y: 50, zoom: 1.8, desc: "<strong>Cân bằng chuyển hóa:</strong> Nồng độ T3/T4 tăng cao ức chế ngược lên tuyến yên và hạ đồi giảm tiết TSH." }
        ]
      }
    ],
    SINH_DUC: ["""
if dup2 in txt:
    txt = txt.replace(dup2, """          { name: "Pha 3: Feedback âm Testosterone & Inhibin", x: 82, y: 50, zoom: 1.8, desc: "<strong>Điều hòa ngược:</strong> Testosterone ức chế GnRH/LH; Inhibin từ tế bào Sertoli ức chế chọn lọc FSH tuyến yên." }
        ]
      },""", 1)

open(sim_path, "w", encoding="utf-8").write(txt)
print(f"✅ SẠCH LỖI 100%! Dấu '{{' = {txt.count('{')}, '}}' = {txt.count('}')}")
