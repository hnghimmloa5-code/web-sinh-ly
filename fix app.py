import os, re

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")
sim_path = os.path.join(WEB_DIR, "sim3d.js")
txt = open(sim_path, "r", encoding="utf-8").read()

# 1. Căn bức ảnh luôn nằm chính giữa tâm khung hình (targetPanY = 0) & tăng độ sắc nét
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
    if (box) box.style.height = '410px';
    const bw = box ? box.clientWidth : 640;
    targetScale = 1.28;
    targetPanX = ((50 - ph.x) / 100) * bw * 0.28;
    targetPanY = 0;
  }

"""

# 2. Nút 👁 Ẩn/Hiện chữ ẩn sạch cả thanh chữ đè trên ảnh lẫn khung giải thích bên dưới
old_btn = txt[txt.find("    // Gắn nút 👁 Ẩn/Hiện chú thích"):txt.find("    let modelBar = document.getElementById('sim3d-models');")]
new_btn = """    // Gắn nút 👁 Ẩn/Hiện chú thích ngay cạnh nút Đóng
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
        if (desc) desc.style.display = hideText ? 'none' : 'block';
        document.querySelectorAll('#sim3d-modal *').forEach(el => {
          if (el.children.length === 0 && el.textContent.includes('Kéo chuột')) {
            el.style.display = hideText ? 'none' : '';
          }
        });
      };
      const closeBtn = document.getElementById('btn-close-3d');
      closeBtn.parentNode.insertBefore(btnToggleTxt, closeBtn);
    }

"""

if old_set and old_btn:
    txt = txt.replace(old_set, new_set, 1).replace(old_btn, new_btn, 1)
    open(sim_path, "w", encoding="utf-8").write(txt)

    html_path = os.path.join(WEB_DIR, "index.html")
    html = open(html_path, "r", encoding="utf-8").read()
    html = re.sub(r'src="sim3d\.js(\?v=\d+)?"', 'src="sim3d.js?v=13"', html)
    open(html_path, "w", encoding="utf-8").write(html)
    print("✅ Đã căn giữa tâm bức ảnh 3D (cao 410px) và hoàn thiện nút 👁 Ẩn chữ (?v=13)!")
