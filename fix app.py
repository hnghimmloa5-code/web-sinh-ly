import os, re

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")
sim_path = os.path.join(WEB_DIR, "sim3d.js")
txt = open(sim_path, "r", encoding="utf-8").read()

# 1. Căn lại tâm camera để khi Zoom vào các pha không bị trôi lệch khỏi khung hình
old_set = txt[txt.find("  function setPhase(idx, model) {"):txt.find("  function selectModel(subIdx) {")]
new_set = """  function setPhase(idx, model) {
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
    targetScale = Math.min(ph.zoom || 1.45, 1.55);
    targetPanX = ((50 - ph.x) / 100) * bw * 0.42;
    targetPanY = ((50 - ph.y) / 100) * bh * 0.25;
  }

"""

# 2. Thêm nút 👁 Ẩn/Hiện chữ & tự làm gọn thanh hướng dẫn đè lên ảnh
old_open = txt[txt.find("  window.openSim3D = function (code) {"):]
new_open = """  window.openSim3D = function (code) {
    currentCode = code || 'MAU';
    const list = getList(currentCode);
    document.getElementById('sim3d-title').textContent = `Mô hình Nổi khối 3D từ Ảnh Giải phẫu (${list.length} mô hình)`;
    document.getElementById('sim3d-modal').classList.remove('hidden');

    // Gắn nút 👁 Ẩn/Hiện chú thích ngay cạnh nút Đóng
    let btnToggleTxt = document.getElementById('btn-toggle-3d-text');
    if (!btnToggleTxt) {
      btnToggleTxt = document.createElement('button');
      btnToggleTxt.id = 'btn-toggle-3d-text';
      btnToggleTxt.className = 'btn-ghost';
      btnToggleTxt.textContent = '👁 Ẩn chữ';
      btnToggleTxt.style.marginRight = '8px';
      let hideText = false;
      btnToggleTxt.onclick = function () {
        hideText = !hideText;
        this.textContent = hideText ? '👁 Hiện chữ' : '👁 Ẩn chữ';
        const desc = document.getElementById('sim3d-desc');
        const hint = document.querySelector('#sim3d-canvas > div:last-child, .sim3d-hint');
        if (desc) desc.style.display = hideText ? 'none' : 'block';
        document.querySelectorAll('#sim3d-modal span, #sim3d-modal small').forEach(el => {
          if (el.textContent.includes('Kéo chuột')) el.parentElement.style.display = hideText ? 'none' : 'flex';
        });
      };
      const closeBtn = document.getElementById('btn-close-3d');
      closeBtn.parentNode.insertBefore(btnToggleTxt, closeBtn);
    }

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

if old_set and old_open:
    txt = txt.replace(old_set, new_set, 1).replace(old_open, new_open, 1)
    open(sim_path, "w", encoding="utf-8").write(txt)

    html_path = os.path.join(WEB_DIR, "index.html")
    html = open(html_path, "r", encoding="utf-8").read()
    html = re.sub(r'src="sim3d\.js(\?v=\d+)?"', 'src="sim3d.js?v=12"', html)
    open(html_path, "w", encoding="utf-8").write(html)
    print("✅ Đã thêm nút 👁 Ẩn/Hiện chữ và căn giữa khung hình 3D (?v=12)!")
