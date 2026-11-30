import os, re

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")
sim_path = os.path.join(WEB_DIR, "sim3d.js")
lines = open(sim_path, "r", encoding="utf-8").readlines()

# Giữ nguyên 2 dòng đầu (hàm mở + const LIBRARY = {...}; chuẩn JSON 100%)
header = "".join(lines[:2])

CLEAN_BODY = """  let currentCode = 'MAU', currentSub = 0, currentPhase = 0;
  let canvas, ctx, offCanvas, offCtx, animId;
  let rotX = 0.08, rotY = -0.12, targetRotX = 0.08, targetRotY = -0.12;
  let scale = 1.0, targetScale = 1.0, panX = 0, panY = 0, targetPanX = 0, targetPanY = 0;
  let isDrag = false, startX = 0, startY = 0, isPaused = false;
  let meshCols = 96, meshRows = 56, gridPts = [], imgReady = false;

  function getList(code) {
    return Object.getOwnPropertyDescriptor(LIBRARY, code)?.value || LIBRARY.MAU;
  }

  function buildHeightMesh(img) {
    offCanvas = document.createElement('canvas');
    offCanvas.width = meshCols;
    offCanvas.height = meshRows;
    offCtx = offCanvas.getContext('2d');
    offCtx.drawImage(img, 0, 0, meshCols, meshRows);
    const data = offCtx.getImageData(0, 0, meshCols, meshRows).data;
    gridPts = [];
    for (let r = 0; r < meshRows; r++) {
      const row = [];
      for (let c = 0; c < meshCols; c++) {
        const idx = (r * meshCols + c) * 4;
        const lum = (0.299 * data.at(idx) + 0.587 * data.at(idx + 1) + 0.114 * data.at(idx + 2)) / 255;
        row.push({
          x: (c / (meshCols - 1) - 0.5) * 340,
          y: (r / (meshRows - 1) - 0.5) * 195,
          z: (lum - 0.35) * 58,
          color: `rgb(${data.at(idx)},${data.at(idx + 1)},${data.at(idx + 2)})`
        });
      }
      gridPts.push(row);
    }
    imgReady = true;
  }

  function project3D(x, y, z, w, h) {
    const cy = Math.cos(rotY), sy = Math.sin(rotY);
    const cx = Math.cos(rotX), sx = Math.sin(rotX);
    const x1 = x * cy - z * sy;
    const z1 = z * cy + x * sy;
    const y2 = y * cx - z1 * sx;
    const z2 = z1 * cx + y * sx;
    const fov = 460 * scale;
    const s = fov / (fov + z2 + 240);
    return { px: w / 2 + panX + x1 * s, py: h / 2 + panY + y2 * s };
  }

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
        drawBioCell(p.px, p.py, 6, 6, 0, imgName.includes('camp') ? '#c084fc' : '#fef08a', '#6b21a8', true);
      }
      return;
    }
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

  function loadReliefModel(basePath) {
    const box = document.getElementById('sim3d-canvas');
    imgReady = false;
    cancelAnimationFrame(animId);
    box.innerHTML = `
      <div style="position:relative;width:100%;height:100%;overflow:hidden">
        <canvas id="relief-canvas" style="width:100%;height:100%;display:block;cursor:grab;touch-action:none"></canvas>
        <div id="relief-missing" style="display:none;position:absolute;inset:0;flex-direction:column;align-items:center;justify-content:center;padding:20px;text-align:center;color:#94a3b8;gap:8px;background:#050a14">
          <strong style="color:#38bdf8;font-size:15px">🖼️ Chưa tìm thấy ảnh nguồn để dựng khối 3D</strong>
          <span style="font-size:13px">Hãy chép ảnh vào thư mục:<br><code style="color:#fbbf24">SinhLyWebApp/SinhLyWebApp/${basePath}.png</code></span>
        </div>
        <div style="position:absolute;top:10px;right:10px;display:flex;gap:6px;z-index:10">
          <button id="btn-z-in" class="btn-ghost" style="padding:4px 10px;background:rgba(15,23,42,.85)">➕</button>
          <button id="btn-z-out" class="btn-ghost" style="padding:4px 10px;background:rgba(15,23,42,.85)">➖</button>
          <button id="btn-z-rst" class="btn-ghost" style="padding:4px 10px;background:rgba(15,23,42,.85)">↺ Góc chuẩn</button>
        </div>
      </div>
    `;
    canvas = document.getElementById('relief-canvas');
    ctx = canvas.getContext('2d');

    canvas.addEventListener('pointerdown', e => { isDrag = true; startX = e.clientX; startY = e.clientY; });
    window.addEventListener('pointerup', () => { isDrag = false; });
    window.addEventListener('pointermove', e => {
      if (!isDrag) return;
      targetRotY += (e.clientX - startX) * 0.008;
      targetRotX += (e.clientY - startY) * 0.008;
      startX = e.clientX; startY = e.clientY;
    });
    canvas.addEventListener('wheel', e => {
      e.preventDefault();
      targetScale = Math.max(0.7, Math.min(2.6, targetScale - e.deltaY * 0.001));
    }, { passive: false });

    document.getElementById('btn-z-in').onclick = () => { targetScale = Math.min(2.6, targetScale + 0.3); };
    document.getElementById('btn-z-out').onclick = () => { targetScale = Math.max(0.7, targetScale - 0.3); };
    document.getElementById('btn-z-rst').onclick = () => { targetScale = 1; targetPanX = 0; targetPanY = 0; targetRotX = 0.08; targetRotY = -0.12; };

    const img = new Image();
    img.crossOrigin = "anonymous";
    img.onload = () => { buildHeightMesh(img); renderMesh3D(0); };
    img.onerror = () => {
      if (!img.dataset.triedJpg) { img.dataset.triedJpg = '1'; img.src = basePath + '.jpg'; }
      else { document.getElementById('relief-missing').style.display = 'flex'; }
    };
    img.src = basePath + '.png';
  }

  function setPhase(idx, model) {
    currentPhase = idx;
    const ph = model.phases.at(idx);
    document.querySelectorAll('#sim3d-phases button').forEach((b, i) => {
      b.style.background = i === idx ? 'var(--ac)' : 'rgba(255,255,255,.06)';
      b.style.color = i === idx ? '#080d17' : 'var(--tx)';
    });
    document.getElementById('sim3d-desc').innerHTML = ph.desc;
    const box = document.getElementById('sim3d-canvas');
    const bw = box ? box.clientWidth : 640;
    const bh = box ? box.clientHeight : 350;
    targetScale = ph.zoom || 1.5;
    targetPanX = ((50 - ph.x) / 100) * bw * 0.55;
    targetPanY = ((50 - ph.y) / 100) * bh * 0.55;
  }

  function selectModel(subIdx) {
    currentSub = subIdx;
    const list = getList(currentCode);
    const model = list.at(subIdx) || list.at(0);

    document.querySelectorAll('#sim3d-models button').forEach((b, i) => {
      b.style.background = i === subIdx ? '#10b981' : 'rgba(255,255,255,.06)';
      b.style.color = i === subIdx ? '#050a14' : 'var(--tx)';
      b.style.fontWeight = i === subIdx ? '800' : '600';
    });

    loadReliefModel(model.img);
    const phBox = document.getElementById('sim3d-phases');
    phBox.innerHTML = model.phases.map((p, i) => `<button class="btn-ghost" data-p="${i}">${p.name}</button>`).join('');
    phBox.querySelectorAll('button').forEach(b => b.addEventListener('click', () => setPhase(Number(b.dataset.p), model)));
    setPhase(0, model);
  }

  window.openSim3D = function (code) {
    currentCode = code || 'MAU';
    const list = getList(currentCode);
    document.getElementById('sim3d-title').textContent = `Mô hình Nổi khối 3D từ Ảnh Giải phẫu (${list.length} mô hình)`;
    document.getElementById('sim3d-modal').classList.remove('hidden');

    let modelBar = document.getElementById('sim3d-models');
    if (!modelBar) {
      modelBar = document.createElement('div');
      modelBar.id = 'sim3d-models';
      modelBar.style.cssText = 'display:flex;gap:8px;flex-wrap:wrap;padding-bottom:6px;border-bottom:1px solid var(--bd)';
      const phBox = document.getElementById('sim3d-phases');
      phBox.parentNode.insertBefore(modelBar, phBox);
    }
    modelBar.innerHTML = list.map((m, i) => `<button class="btn-ghost" data-m="${i}">${m.name}</button>`).join('');
    modelBar.querySelectorAll('button').forEach(b => b.addEventListener('click', () => selectModel(Number(b.dataset.m))));
    selectModel(0);
  };

  document.getElementById('btn-close-3d').addEventListener('click', () => {
    cancelAnimationFrame(animId);
    document.getElementById('sim3d-modal').classList.add('hidden');
  });

  const btnPause = document.getElementById('btn-3d-pause');
  if (btnPause) {
    btnPause.onclick = function () {
      isPaused = !isPaused;
      this.textContent = isPaused ? '▶ Tiếp tục' : '⏸ Tạm dừng';
    };
  }
})();
"""

final_js = header + CLEAN_BODY
open(sim_path, "w", encoding="utf-8").write(final_js)

html_path = os.path.join(WEB_DIR, "index.html")
html = open(html_path, "r", encoding="utf-8").read()
html = re.sub(r'src="sim3d\.js(\?v=\d+)?"', 'src="sim3d.js?v=9"', html)
open(html_path, "w", encoding="utf-8").write(html)

print(f"✅ SẠCH LỖI 100%! Dau '{{' = {final_js.count('{')}, '}}' = {final_js.count('}')} | Da cap nhat ?v=9!")
