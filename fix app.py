import os

sim_path = os.path.join("SinhLyWebApp", "SinhLyWebApp", "sim3d.js")
txt = open(sim_path, "r", encoding="utf-8").read()

start_idx = txt.find("  function renderFrame(t) {")
end_idx = txt.find("  function loop(ms) {")

NEW_RENDER = """  function renderFrame(t) {
    const box = document.getElementById('sim3d-canvas');
    const w = canvas.width = box.clientWidth || 640;
    const h = canvas.height = box.clientHeight || 360;
    ctx.fillStyle = '#050a14';
    ctx.fillRect(0, 0, w, h);

    // Sàn lưới 3D
    ctx.strokeStyle = 'rgba(56, 189, 248, 0.1)';
    ctx.lineWidth = 1;
    for (let g = -160; g <= 160; g += 40) {
      const a = project(g, 105, -160, w, h), b = project(g, 105, 160, w, h);
      ctx.beginPath(); ctx.moveTo(a.px, a.py); ctx.lineTo(b.px, b.py); ctx.stroke();
      const c = project(-160, 105, g, w, h), d = project(160, 105, g, w, h);
      ctx.beginPath(); ctx.moveTo(c.px, c.py); ctx.lineTo(d.px, d.py); ctx.stroke();
    }

    const items = [];

    // 1. TIM MẠCH - MÔ HÌNH 0: PHẢN XẠ ÁP THỤ CẢM THỂ (HUYẾT ÁP)
    if (currentCode === 'TIM_MACH' && currentSub === 0) {
      const rV = currentPhase === 0 ? 58 + 10 * Math.sin(t * 6) : 74;
      for (let x = -140; x <= 140; x += 28) {
        for (let a = 0; a < 360; a += 30) {
          const rad = a * Math.PI / 180;
          items.push({ x, y: Math.cos(rad) * rV, z: Math.sin(rad) * rV, r: 6, c1: '#fb7185', c2: '#881337' });
        }
      }
      items.push({ x: -45, y: -rV, z: 0, r: 17, c1: '#fef08a', c2: '#d97706', label: 'Baroreceptor Xoang cảnh', glow: true });
      items.push({ x: 45, y: rV, z: 0, r: 17, c1: '#fef08a', c2: '#d97706', label: 'Baroreceptor Quai ĐMC', glow: true });
      items.push({ x: 0, y: -120, z: 0, r: 24, c1: '#7dd3fc', c2: '#0369a1', label: 'Hành não (NTS / C1)', glow: true });
      drawTube([{ x: -45, y: -rV, z: 0 }, { x: 0, y: -120, z: 0 }], '#facc15', 3, w, h);
      drawTube([{ x: 45, y: rV, z: 0 }, { x: 0, y: -120, z: 0 }], '#38bdf8', 3, w, h);
      const nPulse = currentPhase === 0 ? 7 : 2;
      for (let k = 0; k < nPulse; k++) {
        const p = (t * (currentPhase === 0 ? 1.8 : 0.6) + k / nPulse) % 1;
        items.push({ x: -45 * (1 - p), y: -rV * (1 - p) - 120 * p, z: 0, r: 8, c1: '#fef08a', c2: '#eab308', glow: true });
      }
      for (let i = 0; i < 24; i++) {
        const bx = ((i * 25 + t * (currentPhase === 0 ? 140 : 65)) % 280) - 140;
        items.push({ x: bx, y: Math.sin(i * 2) * (rV * 0.45), z: Math.cos(i * 3) * (rV * 0.45), r: 9, c1: '#fca5a5', c2: '#dc2626' });
      }
    }
    // 2. TIM MẠCH - MÔ HÌNH 1: HỆ RAAS
    else if (currentCode === 'TIM_MACH' && currentSub === 1) {
      items.push({ x: -120, y: 25, z: 0, r: 26, c1: '#fda4af', c2: '#be123c', label: 'Thận (Tiết Renin)', glow: true });
      items.push({ x: 0, y: -75, z: 0, r: 26, c1: '#93c5fd', c2: '#1d4ed8', label: 'Phổi (Men chuyển ACE)', glow: true });
      items.push({ x: 120, y: 25, z: 0, r: 26, c1: '#fde047', c2: '#b45309', label: currentPhase === 0 ? 'Angiotensin II' : 'Thụ thể AT1 & Aldosterone', glow: true });
      drawTube([{ x: -120, y: 25, z: 0 }, { x: 0, y: -75, z: 0 }, { x: 120, y: 25, z: 0 }], '#38bdf8', 3.5, w, h);
      for (let i = 0; i < 18; i++) {
        const p = (t * 0.75 + i / 18) % 1;
        const seg = p < 0.5 ? p * 2 : (p - 0.5) * 2;
        const x = p < 0.5 ? -120 * (1 - seg) : 120 * seg;
        const y = p < 0.5 ? 25 * (1 - seg) - 75 * seg : -75 * (1 - seg) + 25 * seg;
        items.push({ x, y, z: Math.sin(i + t * 3) * 16, r: 8.5, c1: p < 0.5 ? '#fef08a' : '#f87171', c2: p < 0.5 ? '#ca8a04' : '#991b1b', glow: true });
      }
    }
    // 3. TIM MẠCH - MÔ HÌNH 2: CHU CHUYỂN TIM & VAN TIM
    else if (currentCode === 'TIM_MACH' && currentSub === 2) {
      const sq = currentPhase === 0 ? 1 - 0.22 * Math.abs(Math.sin(t * 4.5)) : 1 + 0.12 * Math.sin(t * 2.5);
      for (let lat = -60; lat <= 60; lat += 20) {
        for (let lon = 0; lon < 360; lon += 24) {
          const rad = lon * Math.PI / 180;
          const rRing = Math.cos(lat * Math.PI / 180) * 82 * sq;
          items.push({ x: Math.cos(rad) * rRing, y: lat * 1.3 * sq + 15, z: Math.sin(rad) * rRing, r: 8.5, c1: '#fda4af', c2: '#be123c' });
        }
      }
      // Van ĐMC & Van 2 lá
      const vOpen = currentPhase === 0 ? 28 : 8;
      items.push({ x: -30, y: -75, z: 0, r: vOpen, c1: '#fef08a', c2: '#d97706', label: currentPhase === 0 ? 'Van ĐMC MỞ' : 'Van ĐMC ĐÓNG', glow: true });
      items.push({ x: 35, y: -55, z: 0, r: currentPhase === 1 ? 26 : 8, c1: '#6ee7b7', c2: '#059669', label: currentPhase === 1 ? 'Van 2 lá MỞ' : 'Van 2 lá ĐÓNG', glow: true });
    }
    // 4. TIM MẠCH - MÔ HÌNH 3: ĐIỆN THẾ HOẠT ĐỘNG CƠ TIM (SÓNG 5 PHA)
    else if (currentCode === 'TIM_MACH' && currentSub === 3) {
      const wavePts = [
        { x: -150, y: 65, z: 0 }, { x: -100, y: 65, z: 0 },
        { x: -90, y: -85, z: 0 }, { x: -75, y: -55, z: 0 },
        { x: 25, y: -50, z: 0 },  { x: 75, y: 65, z: 0 }, { x: 150, y: 65, z: 0 }
      ];
      drawTube(wavePts, '#38bdf8', 4.5, w, h);
      items.push({ x: -90, y: -95, z: 0, r: 12, c1: '#fef08a', c2: '#ca8a04', label: 'Pha 0 (Na⁺ vào)', glow: currentPhase === 0 });
      items.push({ x: -25, y: -52, z: 0, r: 13, c1: '#f87171', c2: '#991b1b', label: 'Pha 2 Cao nguyên (Ca²⁺)', glow: currentPhase === 1 });
      items.push({ x: 55, y: 10, z: 0, r: 11, c1: '#34d399', c2: '#047857', label: 'Pha 3 (K⁺ ra)', glow: false });
      const scanX = -150 + ((t * 95) % 300);
      const scanY = scanX < -100 ? 65 : (scanX < -85 ? -85 : (scanX < 25 ? -52 : (scanX < 75 ? -52 + (scanX - 25) * 2.3 : 65)));
      items.push({ x: scanX, y: scanY, z: 0, r: 11, c1: '#ffffff', c2: '#38bdf8', glow: true });
    }
    // 5. THỤ CẢM THỂ α1, β1, β2, M2 (THẦN KINH)
    else if (currentCode === 'THAN_KINH' && currentSub === 0) {
      const receptors = [
        { x: -115, y: 10, z: 0, label: 'Thụ thể α1 (Co mạch)', c1: '#f87171', c2: '#991b1b', active: currentPhase === 0 },
        { x: -38, y: 10, z: 0, label: 'Thụ thể β1 (Tăng tim)', c1: '#fbbf24', c2: '#b45309', active: currentPhase === 0 },
        { x: 38, y: 10, z: 0, label: 'Thụ thể β2 (Giãn PQ)', c1: '#34d399', c2: '#047857', active: currentPhase === 1 },
        { x: 115, y: 10, z: 0, label: 'Thụ thể M2 (Chậm tim)', c1: '#60a5fa', c2: '#1d4ed8', active: currentPhase === 1 }
      ];
      drawTube([{ x: -155, y: 10, z: 0 }, { x: 155, y: 10, z: 0 }], 'rgba(148,163,184,0.55)', 7, w, h);
      receptors.forEach(rc => {
        const pulseR = rc.active ? 22 + 4 * Math.sin(t * 6) : 16;
        items.push({ x: rc.x, y: rc.y, z: rc.z, r: pulseR, c1: rc.c1, c2: rc.c2, label: rc.label, glow: rc.active });
        if (rc.active) {
          for (let k = 0; k < 5; k++) {
            const ly = -90 + ((t * 75 + k * 18) % 85);
            items.push({ x: rc.x + Math.sin(k + t * 4) * 8, y: ly, z: 0, r: 6.5, c1: '#fef08a', c2: '#eab308', glow: true });
          }
        }
      });
    }
    // 6. CO CƠ VÂN ACTIN - MYOSIN (THẦN KINH - MÔ HÌNH 2)
    else if (currentCode === 'THAN_KINH' && currentSub === 2) {
      const shift = currentPhase === 1 ? 35 + 15 * Math.sin(t * 3) : 0;
      // Sợi dày Myosin ở giữa (đỏ)
      for (let y = -45; y <= 45; y += 30) {
        drawTube([{ x: -65, y, z: 0 }, { x: 65, y, z: 0 }], '#ef4444', 8, w, h);
        items.push({ x: 0, y, z: 0, r: 10, c1: '#fca5a5', c2: '#991b1b', label: y === -45 ? 'Myosin (Đĩa A)' : '' });
      }
      // Sợi mảnh Actin 2 bên trượt vào (xanh)
      for (let y = -60; y <= 60; y += 30) {
        drawTube([{ x: -145 + shift, y, z: 0 }, { x: -35 + shift, y, z: 0 }], '#38bdf8', 4.5, w, h);
        drawTube([{ x: 35 - shift, y, z: 0 }, { x: 145 - shift, y, z: 0 }], '#38bdf8', 4.5, w, h);
      }
      items.push({ x: -145 + shift, y: -70, z: 0, r: 11, c1: '#fef08a', c2: '#ca8a04', label: 'Đĩa Z (Actin trượt vào)', glow: true });
      items.push({ x: 145 - shift, y: -70, z: 0, r: 11, c1: '#fef08a', c2: '#ca8a04', label: 'Đĩa Z', glow: true });
    }
    // 7. TRAO ĐỔI KHÍ PHẾ NANG (HÔ HẤP)
    else if (currentCode === 'HO_HAP') {
      const br = 1 + 0.14 * Math.sin(t * 2.5);
      for (let a = 0; a < 360; a += 20) {
        const rad = a * Math.PI / 180;
        items.push({ x: Math.cos(rad) * 65 * br, y: Math.sin(rad) * 65 * br, z: 0, r: 6, c1: 'rgba(251,113,133,0.6)', c2: '#9f1239' });
        items.push({ x: Math.cos(rad) * 105, y: Math.sin(rad) * 105, z: 0, r: 7, c1: 'rgba(56,189,248,0.45)', c2: '#0369a1' });
      }
      items.push({ x: 0, y: 0, z: 0, r: 16, c1: '#fda4af', c2: '#be123c', label: 'Phế nang (PO₂=104)', glow: true });
      for (let i = 0; i < 20; i++) {
        const ang = (i / 20) * Math.PI * 2 + t * 0.3;
        const isO2 = currentPhase === 0;
        const dist = isO2 ? 25 + ((t * 45 + i * 9) % 80) : 105 - ((t * 45 + i * 9) % 80);
        items.push({
          x: Math.cos(ang) * dist, y: Math.sin(ang) * dist, z: Math.sin(i + t) * 20,
          r: 8.5, c1: isO2 ? '#f87171' : '#38bdf8', c2: isO2 ? '#991b1b' : '#1d4ed8', glow: true
        });
      }
    }
    // 8. MÔ HÌNH ĐẶC TRƯNG CHO MÁU, TIÊU HÓA, TIẾT NIỆU, NỘI TIẾT, SINH DỤC
    else {
      // Ống dẫn / Màng tế bào ngang rõ nét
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
        const rad = a * Math.PI / 180;
        items.push({ x: Math.cos(rad) * 65 * br, y: Math.sin(rad) * 65 * br, z: 0, r: 6, c1: 'rgba(251,113,133,0.6)', c2: '#9f1239' });
        items.push({ x: Math.cos(rad) * 105, y: Math.sin(rad) * 105, z: 0, r: 7, c1: 'rgba(56,189,248,0.45)', c2: '#0369a1' });
      }
      items.push({ x: 0, y: 0, z: 0, r: 16, c1: '#fda4af', c2: '#be123c', label: 'Phế nang (PO₂=104)', glow: true });
      for (let i = 0; i < 20; i++) {
        const ang = (i / 20) * Math.PI * 2 + t * 0.3;
        const isO2 = currentPhase === 0;
        const dist = isO2 ? 25 + ((t * 45 + i * 9) % 80) : 105 - ((t * 45 + i * 9) % 80);
        items.push({
          x: Math.cos(ang) * dist, y: Math.sin(ang) * dist, z: Math.sin(i + t) * 20,
          r: 8.5, c1: isO2 ? '#f87171' : '#38bdf8', c2: isO2 ? '#991b1b' : '#1d4ed8', glow: true
        });
      }
    }
    // 8. MÔ HÌNH ĐẶC TRƯNG CHO MÁU, TIÊU HÓA, TIẾT NIỆU, NỘI TIẾT, SINH DỤC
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

    const projected = items.map(it => ({ ...it, p: project(it.x, it.y, it.z, w, h) }));
    projected.sort((a, b) => b.p.z - a.p.z);
    projected.forEach(it => drawNode(it.p, it.r, it.c1, it.c2, it.label, it.glow));
  }

"""

if start_idx != -1 and end_idx != -1:
    txt = txt[:start_idx] + NEW_RENDER + txt[end_idx:]
    open(sim_path, "w", encoding="utf-8").write(txt)
    print(f"✅ Đã nâng cấp 8 mô hình 3D chuyên biệt sắc nét! Dấu '{{' = {txt.count('{')}, '}}' = {txt.count('}')}")
else:
    print("⚠️ Không tìm thấy vị trí renderFrame!")
