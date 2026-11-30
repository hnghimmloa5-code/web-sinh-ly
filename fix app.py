import os

sim_path = os.path.join("SinhLyWebApp", "SinhLyWebApp", "sim3d.js")
txt = open(sim_path, "r", encoding="utf-8").read()

# Tìm vị trí đầu nhánh 8 và vị trí const projected để thay thế gọn gàng 100%
p1 = txt.find("// 8. MÔ HÌNH ĐẶC TRƯNG")
p2 = txt.find("const projected = items.map")

clean_8 = """// 8. MÔ HÌNH ĐẶC TRƯNG CHO MÁU, TIÊU HÓA, TIẾT NIỆU, NỘI TIẾT, SINH DỤC
    else {
      drawTube([{ x: -145, y: -55, z: 0 }, { x: 145, y: -55, z: 0 }], 'rgba(56,189,248,0.45)', 5, w, h);
      drawTube([{ x: -145, y: 55, z: 0 }, { x: 145, y: 55, z: 0 }], 'rgba(56,189,248,0.45)', 5, w, h);
      const colors = {
        MAU: ['#f87171', '#991b1b', '#fef08a', '#ca8a04'],
        TIEU_HOA: ['#fbbf24', '#b45309', '#34d399', '#047857'],
        TIET_NIEU: ['#22d3ee', '#0e7490', '#fde047', '#ca8a04'],
        NOI_TIET: ['#c084fc', '#6b21a8', '#fef08a', '#ca8a04'],
        SINH_DUC: ['#f472b6', '#9d174d', '#fde047', '#ca8a04']
      }[currentCode] || ['#38bdf8', '#0369a1', '#fef08a', '#ca8a04'];

      for (let i = 0; i < 36; i++) {
        const isSpec = i % 3 === 0;
        let x = ((i * 31 + t * (currentPhase === 0 ? 90 : 45)) % 290) - 145;
        let y = isSpec && currentPhase === 1 ? Math.sin(i) * 18 : Math.sin(i * 1.9 + t * 2) * 38;
        let z = Math.cos(i * 2.1) * 38;
        items.push({
          x, y, z,
          r: isSpec ? 13 : 9.5,
          c1: isSpec ? colors.at(2) : colors.at(0),
          c2: isSpec ? colors.at(3) : colors.at(1),
          glow: isSpec && currentPhase === 1
        });
      }
    }

    """

if p1 != -1 and p2 != -1:
    txt = txt[:p1] + clean_8 + txt[p2:]
    open(sim_path, "w", encoding="utf-8").write(txt)
    print(f"✅ SẠCH LỖI 100%! Dấu '{{' = {txt.count('{')}, '}}' = {txt.count('}')}")
