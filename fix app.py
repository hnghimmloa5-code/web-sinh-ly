import os, re

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")
sim_path = os.path.join(WEB_DIR, "sim3d.js")
txt = open(sim_path, "r", encoding="utf-8").read()

start_fn = txt.find("  function renderPhysiologyOverlay(")
end_fn = txt.find("  function renderMesh3D(t) {")

FULL_25_MOTION = """  function renderPhysiologyOverlay(time, w, h, gx, gy, imgName) {
    const t = time * 0.001;

    // === 1. HỆ MÁU ===
    if (imgName.includes('bach_cau')) {
      if (currentPhase === 0) {
        const c = (t * 0.35) % 1;
        const p = project3D(gx - 55 + c * 110, gy + Math.sin(c * 18) * 3, 35, w, h);
        drawBioCell(p.px, p.py, 13, 13, c * 8, '#ffffff', '#94a3b8', true);
      } else if (currentPhase === 1) {
        const c = (t * 0.4) % 1, sq = Math.sin(c * Math.PI);
        const p = project3D(gx + Math.sin(c * 6) * 6, gy - 45 + c * 95, 36, w, h);
        drawBioCell(p.px, p.py, 14 - sq * 6, 12 + sq * 8, 0, '#f8fafc', '#64748b', true);
      } else {
        const c = (t * 0.5) % 1;
        const pBac = project3D(gx + 18 * (1 - c), gy, 35, w, h);
        const pWbc = project3D(gx - 8 * (1 - c), gy, 36, w, h);
        if (c < 0.75) drawBioCell(pBac.px, pBac.py, 6, 4, t * 2, '#4ade80', '#15803d', true);
        drawBioCell(pWbc.px, pWbc.py, 16 + Math.sin(t * 6) * 2, 15, 0, '#f8fafc', '#64748b', true);
      }
      return;
    }
    if (imgName.includes('fibrin')) {
      for (let i = 0; i < 7; i++) {
        const raw = (t * 0.45 + i * 0.14) % 1;
        const prog = currentPhase === 0 ? raw : Math.min(raw * 1.4, 0.52 + (i % 3) * 0.08);
        const p = project3D(gx - 65 + prog * 130, gy + Math.sin(i * 1.9 + t * 3) * (currentPhase === 0 ? 18 : 8), 35, w, h);
        drawBioCell(p.px, p.py, 10, 6.5, Math.sin(t * 2 + i) * 0.4, '#f87171', '#991b1b', false);
      }
      return;
    }
    if (imgName.includes('abo')) {
      const pull = currentPhase === 0 ? 0 : (0.5 + 0.5 * Math.sin(t * 2));
      for (let i = 0; i < 6; i++) {
        const ang = (i / 6) * Math.PI * 2 + t * 0.4, dist = 38 * (1 - pull * 0.65);
        const p = project3D(gx + Math.cos(ang) * dist, gy + Math.sin(ang) * dist, 35, w, h);
        drawBioCell(p.px, p.py, 9.5, 6.5, ang, '#f87171', '#991b1b', pull > 0.5);
      }
      return;
    }

    // === 2. TIM MẠCH ===
    if (imgName.includes('ap_thu_cam_the')) {
      for (let i = 0; i < 6; i++) {
        const c = (t * 0.75 + i * 0.16) % 1;
        const p = project3D(gx - 40 + c * 80, gy + (currentPhase === 1 ? 15 : -15) * Math.sin(c * Math.PI), 36, w, h);
        drawBioCell(p.px, p.py, 5.5, 5.5, 0, currentPhase === 1 ? '#38bdf8' : '#fef08a', '#ca8a04', true);
      }
      return;
    }
    if (imgName.includes('raas')) {
      for (let i = 0; i < 6; i++) {
        const c = (t * 0.55 + i * 0.16) % 1;
        const p = project3D(gx - 55 + c * 110, gy - Math.sin(c * Math.PI) * 24, 36, w, h);
        drawBioCell(p.px, p.py, 6.5, 6.5, 0, c > 0.5 ? '#f87171' : '#fef08a', '#b91c1c', true);
      }
      return;
    }
    if (imgName.includes('chu_chuyen_tim')) {
      const open = Math.abs(Math.sin(t * 3.5)) * 18;
      const pTop = project3D(gx, gy - 8 - open, 36, w, h);
      const pBot = project3D(gx, gy + 8 + open, 36, w, h);
      drawBioCell(pTop.px, pTop.py, 14, 4, -0.3, '#fef08a', '#d97706', true);
      drawBioCell(pBot.px, pBot.py, 14, 4, 0.3, '#fef08a', '#d97706', true);
      for (let i = 0; i < 5; i++) {
        const c = (t * 0.8 + i * 0.2) % 1;
        const pB = project3D(gx - 35 + c * 75, gy + Math.sin(i + t * 4) * 8, 35, w, h);
        drawBioCell(pB.px, pB.py, 7, 5, 0, '#f87171', '#991b1b', true);
      }
      return;
    }
    if (imgName.includes('dan_truyen_tim')) {
      const c = (t * 0.65) % 1;
      const p = project3D(gx - 48 + c * 96, gy + Math.sin(c * Math.PI * 3) * 16, 36, w, h);
      drawBioCell(p.px, p.py, 9, 9, 0, '#fef08a', '#eab308', true);
      return;
    }

    // === 3. HÔ HẤP ===
    if (imgName.includes('co_hoanh')) {
      const breath = Math.sin(t * 2.2) * 22;
      const pDia = project3D(gx, gy + 15 + breath, 36, w, h);
      drawBioCell(pDia.px, pDia.py, 36, 7, 0, '#fb7185', '#9f1239', true);
      return;
    }
    if (currentCode === 'HO_HAP') {
      for (let i = 0; i < 5; i++) {
        const c = (t * 0.55 + i * 0.2) % 1;
        const pO2 = project3D(gx - 45 + c * 90, gy - 12 + Math.sin(i + t * 3) * 7, 35, w, h);
        const pCO2 = project3D(gx + 45 - c * 90, gy + 12 + Math.cos(i + t * 3) * 7, 35, w, h);
        drawBioCell(pO2.px, pO2.py, 5.5, 5.5, 0, '#f87171', '#b91c1c', true);
        drawBioCell(pCO2.px, pCO2.py, 5.5, 5.5, 0, '#38bdf8', '#0369a1', true);
      }
      return;
    }

    // === 4. TIÊU HÓA ===
    if (currentCode === 'TIEU_HOA') {
      for (let i = 0; i < 6; i++) {
        const c = (t * 0.5 + i * 0.16) % 1;
        const isProton = imgName.includes('te_bao_vien');
        const cx = isProton ? gx + Math.sin(i * 2) * 18 : gx - 45 + c * 90;
        const cy = isProton ? gy + 35 - c * 70 : gy + Math.sin(c * 8 + i) * 10;
        const p = project3D(cx, cy, 36, w, h);
        drawBioCell(p.px, p.py, 6, 6, 0, i % 2 === 0 ? '#fde047' : '#34d399', '#047857', true);
      }
      return;
    }

    // === 5. TIẾT NIỆU ===
    if (currentCode === 'TIET_NIEU') {
      for (let i = 0; i < 6; i++) {
        const c = (t * 0.55 + i * 0.16) % 1;
        const cx = currentPhase === 0 ? gx - 40 + c * 80 : gx + Math.sin(i) * 20;
        const cy = currentPhase === 0 ? gy + Math.sin(i * 1.5) * 14 : gy - 35 + c * 70;
        const p = project3D(cx, cy, 36, w, h);
        drawBioCell(p.px, p.py, 5.5, 5.5, 0, '#38bdf8', '#0284c7', true);
      }
      return;
    }

    // === 6. NỘI TIẾT ===
    if (currentCode === 'NOI_TIET') {
      for (let i = 0; i < 6; i++) {
        const c = (t * 0.55 + i * 0.16) % 1;
        const cx = gx - 45 + c * 90;
        const cy = gy + Math.cos(c * Math.PI * 2 + i) * 14;
        const p = project3D(cx, cy, 36, w, h);
        drawBioCell(p.px, p.py, 6, 6, 0, imgName.includes('camp') ? '#c084fc' : '#fef08a', '#6b21a8', true);
      }
      return;
    }

    // === 7. SINH DỤC ===
    if (currentCode === 'SINH_DUC') {
      const c = (t * 0.4) % 1;
      const pOvum = project3D(gx - 35 + c * 75, gy - Math.sin(c * Math.PI) * 18, 36, w, h);
      drawBioCell(pOvum.px, pOvum.py, 11, 11, 0, '#f472b6', '#be185d', true);
      for (let s = 0; s < 4; s++) {
        const sc = (t * 0.7 + s * 0.25) % 1;
        const pSp = project3D(gx - 45 + sc * 85, gy + (s - 1.5) * 10 + Math.sin(t * 10 + s) * 3, 35, w, h);
        drawBioCell(pSp.px, pSp.py, 6, 3, 0, '#fef08a', '#ca8a04', true);
      }
      return;
    }

    // === 8. THẦN KINH – CƠ ===
    if (imgName.includes('co_co') && currentPhase === 2) {
      const slide = (0.5 + 0.5 * Math.sin(t * 2.5)) * 26;
      const pL = project3D(gx - 42 + slide, gy, 36, w, h);
      const pR = project3D(gx + 42 - slide, gy, 36, w, h);
      drawBioCell(pL.px, pL.py, 15, 5, 0, '#38bdf8', '#0369a1', true);
      drawBioCell(pR.px, pR.py, 15, 5, 0, '#38bdf8', '#0369a1', true);
    } else {
      for (let k = 0; k < 5; k++) {
        const step = ((t * 0.9 + k * 0.2) % 1);
        const cx = currentPhase === 0 ? gx - 50 + Math.floor(step * 4) * 28 : gx + Math.sin(k * 2) * 18;
        const cy = currentPhase === 0 ? gy : gy - 32 + step * 68;
        const p = project3D(cx, cy, 36, w, h);
        drawBioCell(p.px, p.py, 5.5, 5.5, 0, '#fef08a', '#d97706', true);
      }
    }
  }

"""

if start_fn != -1 and end_fn != -1:
    txt = txt[:start_fn] + FULL_25_MOTION + txt[end_fn:]
    open(sim_path, "w", encoding="utf-8").write(txt)

    html_path = os.path.join(WEB_DIR, "index.html")
    html = open(html_path, "r", encoding="utf-8").read()
    html = re.sub(r'src="sim3d\.js(\?v=\d+)?"', 'src="sim3d.js?v=8"', html)
    open(html_path, "w", encoding="utf-8").write(html)
    print(f"🎉 Đã nâng cấp chuyển động sinh lý thực tế cho TRỌN BỘ 25/25 MÔ HÌNH! Dấu '{{' = {txt.count('{')}, '}}' = {txt.count('}')}")
else:
    print("⚠️ Không tìm thấy hàm renderPhysiologyOverlay trong sim3d.js!")
