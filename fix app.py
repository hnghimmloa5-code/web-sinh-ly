import os, re

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")
sim_path = os.path.join(WEB_DIR, "sim3d.js")
txt = open(sim_path, "r", encoding="utf-8").read()

# 1. Căn tâm hình 3D luôn nằm chính giữa khung canvas
txt = re.sub(r'py:\s*h\s*\*\s*0\.48\s*\+\s*panY\s*\+\s*y2\s*\*\s*s', 'py: h / 2 + panY + y2 * s', txt)
txt = re.sub(
    r'const w = canvas\.width = box\.clientWidth \|\| 640;\s*const h = canvas\.height = [^;]+;',
    'const w = canvas.width = box.clientWidth || 640; const h = canvas.height = box.clientHeight || 380;',
    txt
)

# 2. Gắn chế độ "🖼️ Chỉ hiện hình ảnh" <-> "📋 Hiện toàn bộ"
cut = txt.find("  let imageOnlyMode = false;")
if cut == -1:
    cut = txt.find("  window.openSim3D = function (code) {")

TOGGLE_CODE = """  let imageOnlyMode = false;

  function applyViewMode() {
    const btn = document.getElementById('btn-toggle-3d-text');
    const box = document.getElementById('sim3d-canvas');
    const models = document.getElementById('sim3d-models');
    const phases = document.getElementById('sim3d-phases');
    const desc = document.getElementById('sim3d-desc');
    const toolbar = document.getElementById('relief-toolbar');
    const title = document.getElementById('sim3d-title');
    const pauseBtn = document.getElementById('btn-3d-pause');

    if (btn) btn.textContent = imageOnlyMode ? '📋 Hiện toàn bộ' : '🖼️ Chỉ hiện hình ảnh';
    if (models) models.style.display = imageOnlyMode ? 'none' : 'flex';
    if (phases) phases.style.display = imageOnlyMode ? 'none' : 'flex';
    if (desc) desc.style.display = imageOnlyMode ? 'none' : 'block';
    if (toolbar) toolbar.style.display = imageOnlyMode ? 'none' : 'flex';
    if (pauseBtn && pauseBtn.parentElement) {
      pauseBtn.parentElement.style.display = imageOnlyMode ? 'none' : 'flex';
    }
    if (title) {
      title.style.display = imageOnlyMode ? 'none' : 'block';
      if (title.previousElementSibling) {
        title.previousElementSibling.style.display = imageOnlyMode ? 'none' : 'block';
      }
    }
    if (box) {
      box.style.height = imageOnlyMode ? '75vh' : '380px';
    }
    if (imageOnlyMode) {
      targetScale = 1.1;
      targetPanX = 0;
      targetPanY = 0;
    }
  }

  window.openSim3D = function (code) {
    currentCode = code || 'MAU';
    const list = getList(currentCode);
    document.getElementById('sim3d-title').textContent = `Mô hình Nổi khối 3D từ Ảnh Giải phẫu (${list.length} mô hình)`;
    document.getElementById('sim3d-modal').classList.remove('hidden');

    let btnToggle = document.getElementById('btn-toggle-3d-text');
    if (!btnToggle) {
      btnToggle = document.createElement('button');
      btnToggle.id = 'btn-toggle-3d-text';
      btnToggle.className = 'btn-ghost';
      btnToggle.style.cssText = 'margin-right:8px;border-color:#38bdf8;color:#38bdf8;font-weight:700';
      btnToggle.onclick = function () {
        imageOnlyMode = !imageOnlyMode;
        applyViewMode();
      };
      const closeBtn = document.getElementById('btn-close-3d');
      closeBtn.parentNode.insertBefore(btnToggle, closeBtn);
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
    applyViewMode();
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

if cut != -1:
    txt = txt[:cut] + TOGGLE_CODE
    open(sim_path, "w", encoding="utf-8").write(txt)

    html_path = os.path.join(WEB_DIR, "index.html")
    html = open(html_path, "r", encoding="utf-8").read()
    html = re.sub(r'src="sim3d\.js(\?v=\d+)?"', 'src="sim3d.js?v=17"', html)
    open(html_path, "w", encoding="utf-8").write(html)
    print(f"✅ Hoàn tất nút '🖼️ Chỉ hiện hình ảnh' / '📋 Hiện toàn bộ' (?v=17)! Dấu '{{' = {txt.count('{')}, '}}' = {txt.count('}')}")
