import os

sim_path = os.path.join("SinhLyWebApp", "SinhLyWebApp", "sim3d.js")
txt = open(sim_path, "r", encoding="utf-8").read()

# Cắt từ chỗ bắt đầu hàm selectModel và ghi lại phần đuôi chuẩn xác 100%
cut_pos = txt.find("function selectModel")
if cut_pos != -1:
    clean_tail = """function selectModel(subIdx) {
    currentSub = subIdx;
    currentPhase = 0;
    const list = LIBRARY.TIM_MACH && LIBRARY[currentCode] ? LIBRARY[currentCode] : LIBRARY.TIM_MACH;
    const model = list.at(subIdx) || list.at(0);

    document.querySelectorAll('#sim3d-models button').forEach((b, i) => {
      b.style.background = i === subIdx ? '#10b981' : 'rgba(255,255,255,.06)';
      b.style.color = i === subIdx ? '#050a14' : 'var(--tx)';
      b.style.fontWeight = i === subIdx ? '800' : '600';
    });

    const phBox = document.getElementById('sim3d-phases');
    phBox.innerHTML = model.phases.map((p, i) => `<button class="btn-ghost" data-p="${i}">${p.name}</button>`).join('');
    phBox.querySelectorAll('button').forEach(b => b.addEventListener('click', () => setPhase(Number(b.dataset.p), model)));
    setPhase(0, model);
  }

  function setPhase(idx, model) {
    currentPhase = idx;
    document.querySelectorAll('#sim3d-phases button').forEach((b, i) => {
      b.style.background = i === idx ? 'var(--ac)' : 'rgba(255,255,255,.06)';
      b.style.color = i === idx ? '#080d17' : 'var(--tx)';
    });
    document.getElementById('sim3d-desc').innerHTML = model.phases.at(idx).desc;
    if (isPaused) renderFrame(performance.now() * 0.001);
  }

  window.openSim3D = function (code) {
    currentCode = code || 'TIM_MACH';
    const list = LIBRARY[currentCode] || LIBRARY.TIM_MACH;
    document.getElementById('sim3d-title').textContent = `Phòng thí nghiệm Cơ chế 3D (${list.length} mô hình chuyên sâu)`;
    document.getElementById('sim3d-modal').classList.remove('hidden');
    initCanvas();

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
    cancelAnimationFrame(animId);
    loop(0);
  };

  document.getElementById('btn-close-3d').addEventListener('click', () => {
    cancelAnimationFrame(animId);
    document.getElementById('sim3d-modal').classList.add('hidden');
  });
  document.getElementById('btn-3d-pause').addEventListener('click', function () {
    isPaused = !isPaused;
    this.textContent = isPaused ? '▶ Tiếp tục' : '⏸ Tạm dừng';
  });
})();
"""
    open(sim_path, "w", encoding="utf-8").write(txt[:cut_pos] + clean_tail)
    print("✅ Đã sửa sạch 100% file sim3d.js!")
