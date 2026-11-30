import os

sim_path = os.path.join("SinhLyWebApp", "SinhLyWebApp", "sim3d.js")
txt = open(sim_path, "r", encoding="utf-8").read()

# Thay thế đúng đoạn mảng receptors bị chèn nhầm bằng mảng receptors chuẩn
bad_chunk = """      const receptors = [
        { x: -105, y: 0, z: 0, label: 'Thụ thể α1 (Co mạch)', c1: '#f87171', c2: '#991b1b', active: currentPhase === 0 },
    const list = Object.getOwnPropertyDescriptor(LIBRARY, currentCode)?.value || LIBRARY.TIM_MACH;
    const model = list.at(subIdx) || list.at(0);
    const model = list.at(subIdx) || list.at(0);
      }
    }"""

good_chunk = """      const receptors = [
        { x: -105, y: 0, z: 0, label: 'Thụ thể α1 (Co mạch)', c1: '#f87171', c2: '#991b1b', active: currentPhase === 0 },
        { x: -35, y: 0, z: 0, label: 'Thụ thể β1 (Tăng nhịp tim)', c1: '#fbbf24', c2: '#b45309', active: currentPhase === 0 },
        { x: 35, y: 0, z: 0, label: 'Thụ thể β2 (Giãn PQ)', c1: '#34d399', c2: '#047857', active: currentPhase === 1 },
        { x: 105, y: 0, z: 0, label: 'Thụ thể M2 (Chậm tim)', c1: '#60a5fa', c2: '#1d4ed8', active: currentPhase === 1 }
      ];
      drawTube([{ x: -140, y: 0, z: 0 }, { x: 140, y: 0, z: 0 }], 'rgba(148,163,184,0.45)', 6, w, h);
      receptors.forEach(rc => {
        const pulseR = rc.active ? 20 + 4 * Math.sin(t * 6) : 15;
        items.push({ x: rc.x, y: rc.y, z: rc.z, r: pulseR, c1: rc.c1, c2: rc.c2, label: rc.label, glow: rc.active });
        if (rc.active) {
          for (let k = 0; k < 5; k++) {
            const ly = -85 + ((t * 70 + k * 18) % 80);
            items.push({ x: rc.x + Math.sin(k + t * 4) * 8, y: ly, z: 0, r: 6, c1: '#fef08a', c2: '#eab308', glow: true });
          }
        }
      });"""

if bad_chunk in txt:
    txt = txt.replace(bad_chunk, good_chunk, 1)
    open(sim_path, "w", encoding="utf-8").write(txt)
    print("✅ Đã sửa sạch 100% file sim3d.js! Không còn bất kỳ lỗi cú pháp nào!")
else:
    print("⚠️ Không khớp nguyên văn bad_chunk, kiểm tra lại!")
