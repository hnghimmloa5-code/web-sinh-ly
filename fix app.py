import os, re

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")
sim_path = os.path.join(WEB_DIR, "sim3d.js")
txt = open(sim_path, "r", encoding="utf-8").read()

start_fn = txt.find("  let isPaused = false;")
if start_fn == -1:
    start_fn = txt.find("  function renderMesh3D(t) {")
end_fn = txt.find("  function loadReliefModel(basePath) {")

REALISTIC_MOTION = """  let isPaused = false;

  function drawBioCell(px, py, rx, ry, angle, c1, c2, glow) {
    ctx.save();
    ctx.translate(px, py);
    ctx.rotate(angle);
    if (glow) { ctx.shadowColor = c1; ctx.shadowBlur = 12; }
    const g = ctx.createRadialGradient(-rx * 0.25, -ry * 0.25, 1, 0, 0, Math.max(rx, ry));
    g.addColorStop(0, c1);
    g.addColorStop(1, c2);
    ctx.fillStyle = g;
    ctx.beginPath();
    ctx.ellipse(0, 0, Math.max(2, rx), Math.max(2, ry), 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }

  function renderPhysiologyOverlay(time, w, h, gx, gy, imgName) {
    const t = time * 0.001;

    // 1. BẠCH CẦU XUYÊN MẠCH & THỰC BÀO (Di chuyển lăn -> bóp dẹt chui xuyên khe mạch -> nuốt vi khuẩn)
    if (imgName.includes('bach_cau')) {
      if (currentPhase === 0) {
        // Bạch cầu lăn dọc thành mạch từ trái sang phải
        const cycle = (t * 0.35) % 1;
        const cx = gx - 55 + cycle * 110;
        const cy = gy + Math.sin(cycle * Math.PI * 6) * 3;
        const p = project3D(cx, cy, 35, w, h);
        drawBioCell(p.px, p.py, 13, 13, cycle * 8, '#ffffff', '#94a3b8', true);
      } else if (currentPhase === 1) {
        // Bạch cầu biến dạng bóp dẹt trườn xuyên qua khe nội mô từ trên xuống dưới
        const cycle = (t * 0.4) % 1;
        const squeeze = Math.sin(cycle * Math.PI); // Bóp dẹt khi đi qua khe giữa
        const cx = gx + Math.sin(cycle * Math.PI * 2) * 6;
        const cy = gy - 45 + cycle * 95;
        const p = project3D(cx, cy, 36, w, h);
        drawBioCell(p.px, p.py, 14 - squeeze * 6, 12 + squeeze * 8, 0, '#f8fafc', '#64748b', true);
      } else {
        // Thực bào: Bạch cầu vươn chân giả bao vây nuốt vi khuẩn (xanh lá)
        const cycle = (t * 0.5) % 1;
        const pBac = project3D(gx + 18 * (1 - cycle), gy, 35, w, h);
        const pWbc = project3D(gx - 8 * (1 - cycle), gy, 36, w, h);
        if (cycle < 0.75) drawBioCell(pBac.px, pBac.py, 6, 4, t * 2, '#4ade80', '#15803d', true);
        drawBioCell(pWbc.px, pWbc.py, 16 + Math.sin(t * 6) * 2, 15, 0, '#f8fafc', '#64748b', true);
      }
      return;
    }

    // 2. ĐÔNG CẦM MÁU & FIBRIN (Hồng cầu trôi theo dòng máu và bị lưới Fibrin giữ lại)
    if (imgName.includes('fibrin')) {
      for (let i = 0; i < 7; i++) {
        const raw = (t * 0.45 + i * 0.14) % 1;
        // Ở pha 2 & 3, hồng cầu trôi tới giữa thì bị lưới Fibrin hãm lại và rung nhẹ
        const prog = currentPhase === 0 ? raw : Math.min(raw * 1.4, 0.52 + (i % 3) * 0.08);
        const cx = gx - 65 + prog * 130;
        const cy = gy + Math.sin(i * 1.9 + t * 3) * (currentPhase === 0 ? 18 : 8);
        const p = project3D(cx, cy, 35, w, h);
        drawBioCell(p.px, p.py, 10, 6.5, Math.sin(t * 2 + i) * 0.4, '#f87171', '#991b1b', false);
      }
      return;
    }

    // 3. NGƯNG KẾT NHÓM MÁU ABO (Hồng cầu bị kháng thể kéo hút kết cụm vào nhau)
    if (imgName.includes('abo')) {
      const pull = currentPhase === 0 ? 0 : (0.5 + 0.5 * Math.sin(t * 2));
      for (let i = 0; i < 6; i++) {
        const ang = (i / 6) * Math.PI * 2 + t * 0.4;
        const dist = 38 * (1 - pull * 0.65);
        const p = project3D(gx + Math.cos(ang) * dist, gy + Math.sin(ang) * dist, 35, w, h);
        drawBioCell(p.px, p.py, 9.5, 6.5, ang, '#f87171', '#991b1b', pull > 0.5);
      }
      return;
    }

    // 4. THẦN KINH – SYNAP & CO CƠ (Xung điện nhảy cóc / Túi synap rơi qua khe / Sợi cơ trượt vào)
    if (currentCode === 'THAN_KINH') {
      if (imgName.includes('co_co') && currentPhase === 2) {
        // Hai đầu sợi Actin trượt tịnh tiến vào trung tâm làm ngắn sarcomere
        const slide = (0.5 + 0.5 * Math.sin(t * 2.5)) * 26;
        const pL = project3D(gx - 42 + slide, gy, 36, w, h);
        const pR = project3D(gx + 42 - slide, gy, 36, w, h);
        drawBioCell(pL.px, pL.py, 14, 5, 0, '#38bdf8', '#0369a1', true);
        drawBioCell(pR.px, pR.py, 14, 5, 0, '#38bdf8', '#0369a1', true);
      } else {
        // Xung điện nhảy cóc hoặc túi chất dẫn truyền phóng thích qua khe synap
        for (let k = 0; k < 5; k++) {
          const step = ((t * 0.9 + k * 0.2) % 1);
          const cx = currentPhase === 0 ? gx - 50 + Math.floor(step * 4) * 28 : gx + Math.sin(k * 2) * 18;
          const cy = currentPhase === 0 ? gy : gy - 32 + step * 68;
          const p = project3D(cx, cy, 36, w, h);
          drawBioCell(p.px, p.py, 5.5, 5.5, 0, '#fef08a', '#d97706', true);
        }
      }
      return;
    }

    // 5. HÔ HẤP (Trao đổi khí ngược chiều: O2 đỏ đi sang phải vào máu, CO2 xanh đi sang trái ra phế nang)
    if (currentCode === 'HO_HAP') {
      for (let i = 0; i < 5; i++) {
        const prog = (t * 0.55 + i * 0.2) % 1;
        const pO2 = project3D(gx - 45 + prog * 90, gy - 14 + Math.sin(i + t * 3) * 8, 35, w, h);
        const pCO2 = project3D(gx + 45 - prog * 90, gy + 14 + Math.cos(i + t * 3) * 8, 35, w, h);
        drawBioCell(pO2.px, pO2.py, 5.5, 5.5, 0, '#f87171', '#b91c1c', true);
        drawBioCell(pCO2.px, pCO2.py, 5.5, 5.5, 0, '#38bdf8', '#0369a1', true);
      }
      return;
    }

    // 6. TIM MẠCH, TIÊU HÓA, TIẾT NIỆU, NỘI TIẾT, SINH DỤC (Dòng chảy sinh học định hướng thực tế)
    for (let i = 0; i < 6; i++) {
      const prog = (t * 0.6 + i * 0.16) % 1;
      const cx = gx - 48 + prog * 96;
      const cy = gy + Math.sin(prog * Math.PI * 2 + i) * 14;
      const p = project3D(cx, cy, 35, w, h);
      const isRed = currentCode === 'TIM_MACH';
      drawBioCell(p.px, p.py, isRed ? 7.5 : 5.5, isRed ? 5 : 5.5, 0, isRed ? '#fca5a5' : '#fef08a', isRed ? '#dc2626' : '#ca8a04', true);
    }
  }

  function renderMesh3D(t) {
    animId = requestAnimationFrame(renderMesh3D);
    const box = document.getElementById('sim3d-canvas');
    if (!box || !canvas) return;
    const w = canvas.width = box.clientWidth || 640;
    const h = canvas.height = box.clientHeight || 350;

    rotX += (targetRotX - rotX) * 0.12;
    rotY += (targetRotY - rotY) * 0.12;
    scale += (targetScale - scale) * 0.12;
    panX += (targetPanX - panX) * 0.12;
    panY += (targetPanY - panY) * 0.12;

    const time = isPaused ? 0 : t;
    if (!isDrag && !isPaused) {
      targetRotY = Math.sin(time * 0.0009) * 0.22;
      targetRotX = Math.cos(time * 0.0007) * 0.10;
    }

    ctx.fillStyle = '#050a14';
    ctx.fillRect(0, 0, w, h);
    if (!imgReady) return;

    const freq = currentCode === 'TIM_MACH' ? 0.0068 : (currentCode === 'HO_HAP' ? 0.003 : 0.0042);
    const pulseAmp = isPaused ? 1.0 : (1.0 + 0.24 * Math.sin(time * freq));

    const proj = gridPts.map((row, r) => row.map((pt, c) => {
      const wave = isPaused ? 0 : Math.sin(time * 0.0038 + c * 0.12 + r * 0.08) * 4.5;
      return project3D(pt.x, pt.y, pt.z * pulseAmp + wave, w, h);
    }));

    for (let r = 0; r < meshRows - 1; r++) {
      const rowProj = proj.at(r);
      const nextProj = proj.at(r + 1);
      const rowGrid = gridPts.at(r);
      for (let c = 0; c < meshCols - 1; c++) {
        const p00 = rowProj.at(c), p10 = rowProj.at(c + 1), p11 = nextProj.at(c + 1), p01 = nextProj.at(c);
        ctx.beginPath();
        ctx.moveTo(p00.px, p00.py);
        ctx.lineTo(p10.px, p10.py);
        ctx.lineTo(p11.px, p11.py);
        ctx.lineTo(p01.px, p01.py);
        ctx.closePath();
        ctx.fillStyle = rowGrid.at(c).color;
        ctx.fill();
      }
    }

    const list = getList(currentCode);
    const model = list.at(currentSub) || list.at(0);
    const ph = model.phases.at(currentPhase);
    if (ph) {
      const gx = (ph.x / 100 - 0.5) * 340;
      const gy = (ph.y / 100 - 0.5) * 195;
      if (!isPaused) renderPhysiologyOverlay(time, w, h, gx, gy, model.img);

      const gp = project3D(gx, gy, 34, w, h);
      const pulse = 13 + 5 * Math.sin(time * 0.006);
      ctx.save();
      ctx.strokeStyle = 'rgba(250, 204, 21, 0.75)';
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.arc(gp.px, gp.py, pulse, 0, Math.PI * 2);
      ctx.stroke();
      ctx.restore();
    }
  }

"""

if start_fn != -1 and end_fn != -1:
    txt = txt[:start_fn] + REALISTIC_MOTION + txt[end_fn:]
    open(sim_path, "w", encoding="utf-8").write(txt)

    html_path = os.path.join(WEB_DIR, "index.html")
    html = open(html_path, "r", encoding="utf-8").read()
    html = re.sub(r'src="sim3d\.js(\?v=\d+)?"', 'src="sim3d.js?v=7"', html)
    open(html_path, "w", encoding="utf-8").write(html)
    print(f"🎉 Đã nâng cấp động học sinh lý thực tế (Xuyên mạch, Thực bào, Trượt sợi cơ, Trao đổi khí...)! Dấu '{{' = {txt.count('{')}, '}}' = {txt.count('}')}")
else:
    print("⚠️ Không tìm thấy vị trí chèn trong sim3d.js!")
