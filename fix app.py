import os, re

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")
sim_path = os.path.join(WEB_DIR, "sim3d.js")
txt = open(sim_path, "r", encoding="utf-8").read()

# 1. Căn tâm chiếu 3D chuẩn giữa khung (h / 2) để không bao giờ bị tụt xuống đáy
txt = re.sub(r'py:\s*h\s*\*\s*0\.48\s*\+\s*panY\s*\+\s*y2\s*\*\s*s', 'py: h / 2 + panY + y2 * s', txt)

# 2. Nâng cấp hàm loadReliefModel hỗ trợ Kéo di chuyển tự do (1 ngón / 2 ngón / Chuột)
start_load = txt.find("  function loadReliefModel(basePath) {")
end_load = txt.find("  function setPhase(idx, model) {")

INTERACTIVE_LOAD = """  let touchMode = 'rotate', lastPinchDist = 0;

  function loadReliefModel(basePath) {
    const box = document.getElementById('sim3d-canvas');
    imgReady = false;
    cancelAnimationFrame(animId);
    box.style.height = '380px';
    box.innerHTML = `
      <div style="position:relative;width:100%;height:380px;overflow:hidden;background:#050a14">
        <canvas id="relief-canvas" style="width:100%;height:380px;display:block;cursor:grab;touch-action:none"></canvas>
        <div id="relief-missing" style="display:none;position:absolute;inset:0;flex-direction:column;align-items:center;justify-content:center;padding:20px;text-align:center;color:#94a3b8;gap:8px;background:#050a14">
          <strong style="color:#38bdf8;font-size:15px">🖼️ Chưa tìm thấy ảnh nguồn để dựng khối 3D</strong>
          <span style="font-size:13px">Hãy chép ảnh vào thư mục:<br><code style="color:#fbbf24">SinhLyWebApp/SinhLyWebApp/${basePath}.png</code></span>
        </div>
        <div style="position:absolute;top:10px;right:10px;display:flex;gap:6px;flex-wrap:wrap;justify-content:flex-end;z-index:10">
          <button id="btn-mode-move" class="btn-ghost" style="padding:4px 10px;background:rgba(15,23,42,.88);border-color:#38bdf8;color:#38bdf8">🔄 Đang: Xoay 3D</button>
          <button id="btn-z-in" class="btn-ghost" style="padding:4px 10px;background:rgba(15,23,42,.88)">➕</button>
          <button id="btn-z-out" class="btn-ghost" style="padding:4px 10px;background:rgba(15,23,42,.88)">➖</button>
          <button id="btn-z-rst" class="btn-ghost" style="padding:4px 10px;background:rgba(15,23,42,.88)">↺ Về giữa</button>
        </div>
      </div>
    `;
    canvas = document.getElementById('relief-canvas');
    ctx = canvas.getContext('2d');

    const btnMode = document.getElementById('btn-mode-move');
    btnMode.onclick = () => {
      touchMode = touchMode === 'rotate' ? 'pan' : 'rotate';
      btnMode.textContent = touchMode === 'pan' ? '✋ Đang: Kéo di chuyển' : '🔄 Đang: Xoay 3D';
      btnMode.style.borderColor = touchMode === 'pan' ? '#10b981' : '#38bdf8';
      btnMode.style.color = touchMode === 'pan' ? '#10b981' : '#38bdf8';
      canvas.style.cursor = touchMode === 'pan' ? 'move' : 'grab';
    };

    // Hỗ trợ chuột (Trái xoay, Phải hoặc Shift+Trái kéo di chuyển tự do)
    canvas.addEventListener('contextmenu', e => e.preventDefault());
    canvas.addEventListener('mousedown', e => {
      isDrag = true;
      startX = e.clientX; startY = e.clientY;
      canvas.dataset.btn = (e.button === 2 || e.shiftKey || touchMode === 'pan') ? 'pan' : 'rotate';
    });
    window.addEventListener('mouseup', () => { isDrag = false; });
    window.addEventListener('mousemove', e => {
      if (!isDrag) return;
      const dx = e.clientX - startX, dy = e.clientY - startY;
      if (canvas.dataset.btn === 'pan') {
        targetPanX += dx;
        targetPanY += dy;
      } else {
        targetRotY += dx * 0.008;
        targetRotX += dy * 0.008;
      }
      startX = e.clientX; startY = e.clientY;
    });

    // Hỗ trợ cảm ứng điện thoại (1 ngón xoay/kéo theo nút chọn, 2 ngón kéo di chuyển + chụm phóng to)
    canvas.addEventListener('touchstart', e => {
      if (e.touches.length === 1) {
        isDrag = true;
        startX = e.touches.item(0).clientX;
        startY = e.touches.item(0).clientY;
      } else if (e.touches.length === 2) {
        isDrag = true;
        const t0 = e.touches.item(0), t1 = e.touches.item(1);
        startX = (t0.clientX + t1.clientX) / 2;
        startY = (t0.clientY + t1.clientY) / 2;
        lastPinchDist = Math.hypot(t1.clientX - t0.clientX, t1.clientY - t0.clientY);
      }
    }, { passive: false });

    canvas.addEventListener('touchmove', e => {
      e.preventDefault();
      if (e.touches.length === 1 && isDrag) {
        const dx = e.touches.item(0).clientX - startX;
        const dy = e.touches.item(0).clientY - startY;
        if (touchMode === 'pan') {
          targetPanX += dx;
          targetPanY += dy;
        } else {
          targetRotY += dx * 0.009;
          targetRotX += dy * 0.009;
        }
        startX = e.touches.item(0).clientX;
        startY = e.touches.item(0).clientY;
      } else if (e.touches.length === 2) {
        const t0 = e.touches.item(0), t1 = e.touches.item(1);
        const midX = (t0.clientX + t1.clientX) / 2;
        const midY = (t0.clientY + t1.clientY) / 2;
        targetPanX += midX - startX;
        targetPanY += midY - startY;
        startX = midX; startY = midY;

        const dist = Math.hypot(t1.clientX - t0.clientX, t1.clientY - t0.clientY);
        if (lastPinchDist > 0) {
          targetScale = Math.max(0.6, Math.min(3.0, targetScale * (dist / lastPinchDist)));
        }
        lastPinchDist = dist;
      }
    }, { passive: false });

    canvas.addEventListener('touchend', () => { isDrag = false; lastPinchDist = 0; });

    canvas.addEventListener('wheel', e => {
      e.preventDefault();
      targetScale = Math.max(0.6, Math.min(3.0, targetScale - e.deltaY * 0.001));
    }, { passive: false });

    document.getElementById('btn-z-in').onclick = () => { targetScale = Math.min(3.0, targetScale + 0.3); };
    document.getElementById('btn-z-out').onclick = () => { targetScale = Math.max(0.6, targetScale - 0.3); };
    document.getElementById('btn-z-rst').onclick = () => { targetScale = 1.15; targetPanX = 0; targetPanY = 0; targetRotX = 0.06; targetRotY = -0.08; };

    const img = new Image();
    img.crossOrigin = "anonymous";
    img.onload = () => { buildHeightMesh(img); renderMesh3D(0); };
    img.onerror = () => {
      if (!img.dataset.triedJpg) { img.dataset.triedJpg = '1'; img.src = basePath + '.jpg'; }
      else { document.getElementById('relief-missing').style.display = 'flex'; }
    };
    img.src = basePath + '.png';
  }

"""

if start_load != -1 and end_load != -1:
    txt = txt[:start_load] + INTERACTIVE_LOAD + txt[end_load:]
    open(sim_path, "w", encoding="utf-8").write(txt)

    html_path = os.path.join(WEB_DIR, "index.html")
    html = open(html_path, "r", encoding="utf-8").read()
    html = re.sub(r'src="sim3d\.js(\?v=\d+)?"', 'src="sim3d.js?v=15"', html)
    open(html_path, "w", encoding="utf-8").write(html)
    print(f"🎉 Đã nâng cấp tính năng Kéo di chuyển & Xoay 3D cho cả Điện thoại và Máy tính (?v=15)! Dấu '{{' = {txt.count('{')}, '}}' = {txt.count('}')}")
