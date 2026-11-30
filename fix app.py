import os, re

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")

# 1. Dọn sạch thẻ three.min.js và jsdelivr bị lỗi trong index.html
html_path = os.path.join(WEB_DIR, "index.html")
html = open(html_path, "r", encoding="utf-8").read()
html = re.sub(r'<script[^>]*three(\.min)?\.js[^>]*></script>\s*', '', html)
html = re.sub(r'<script[^>]*jsdelivr\.net[^>]*></script>\s*', '', html)
open(html_path, "w", encoding="utf-8").write(html)

# Xóa file three.min.js lỗi nếu có
three_path = os.path.join(WEB_DIR, "three.min.js")
if os.path.exists(three_path):
    os.remove(three_path)

# 2. Ghi file sim3d.js chạy động cơ 3D thuần 100% (0 phụ thuộc thư viện ngoài)
SIM3D_NATIVE = """(function () {
  let canvas, ctx, animId, isPaused = false;
  let rotX = 0.35, rotY = 0.4, isDrag = false, prevX = 0, prevY = 0, zoom = 1.0;
  let currentCode = 'MAU', currentPhase = 0;

  const SCENARIOS = {
    MAU: {
      title: "Chương I: Đông cầm máu & Mạng lưới Fibrin 3D",
      phases: [
        { name: "1. Co mạch & Kết tập tiểu cầu", desc: "<strong>Pha cầm máu kỳ đầu (Guyton Ch.37):</strong> Khi thành mạch tổn thương, tiểu cầu (vàng) tiếp xúc collagen, hoạt hóa phóng thích ADP và Thromboxane A2 tạo nút tiểu cầu bịt tạm vết rách." },
        { name: "2. Đông máu & Lưới Fibrin", desc: "<strong>Pha đông máu huyết tương:</strong> Thrombin chuyển Fibrinogen hòa tan thành các sợi <strong>Fibrin không hòa tan (xanh lam)</strong> đan chéo, giam giữ hồng cầu (đỏ) tạo cục máu đông bền vững." }
      ]
    },
    TIM_MACH: {
      title: "Chương II: Chu chuyển tim & Đóng mở van 3D",
      phases: [
        { name: "1. Tâm thất thu (Tống máu)", desc: "<strong>Kỳ Tâm thất thu (Guyton Ch.9):</strong> Áp suất thất trái vượt 80 mmHg làm mở van động mạch chủ, tống máu giàu O₂ ra vòng đại tuần hoàn; đồng thời van 2 lá đóng chặt (tiếng tim T1)." },
        { name: "2. Tâm trương (Đổ đầy thất)", desc: "<strong>Kỳ Tâm trương:</strong> Cơ thất giãn, áp suất thất giảm nhanh làm đóng van động mạch chủ (tiếng tim T2), mở van nhĩ-thất để máu từ tâm nhĩ đổ xuống tâm thất." }
      ]
    },
    HO_HAP: {
      title: "Chương III: Trao đổi khí Phế nang – Mao mạch 3D",
      phases: [
        { name: "1. Khuếch tán O₂ vào máu", desc: "<strong>Khuếch tán qua màng hô hấp (Guyton Ch.40):</strong> Phân áp PO₂ phế nang (104 mmHg) cao hơn máu tĩnh mạch phổi (40 mmHg), đẩy phân tử <strong>O₂ (đỏ)</strong> đi xuyên màng vào gắn với Hemoglobin." },
        { name: "2. Thải trừ CO₂ ra phế nang", desc: "<strong>Khuếch tán ngược chiều:</strong> Phân áp PCO₂ máu tĩnh mạch (45 mmHg) cao hơn phế nang (40 mmHg), đẩy <strong>CO₂ (xanh dương)</strong> vào lòng phế nang để thở ra ngoài." }
      ]
    },
    TIEU_HOA: {
      title: "Chương IV: Sóng nhu động & Hấp thu Vi nhung mao 3D",
      phases: [
        { name: "1. Sóng nhu động đẩy thức ăn", desc: "<strong>Vận động ống tiêu hóa (Guyton Ch.63):</strong> Vòng cơ trơn co thắt phía sau khối thức ăn và giãn phía trước tạo sóng nhu động tịnh tiến dọc lòng ruột non." },
        { name: "2. Hấp thu qua bờ bàn chải", desc: "<strong>Hấp thu dưỡng chất (Guyton Ch.66):</strong> Glucose và Axit amin đồng vận chuyển cùng ion Na⁺ qua màng đỉnh tế bào biểu mô ruột vào hệ mao mạch dưới niêm mạc." }
      ]
    },
    TIET_NIEU: {
      title: "Chương V: Lọc cầu thận & Tái hấp thu Ống thận 3D",
      phases: [
        { name: "1. Siêu lọc tại Cầu thận", desc: "<strong>Áp suất lọc hữu hiệu (Guyton Ch.27):</strong> Áp suất thủy tĩnh mao mạch cầu thận (60 mmHg) thắng áp suất keo và bao Bowman, đẩy nước và chất hòa tan vào khoang Bowman." },
        { name: "2. Tái hấp thu Na⁺ & Nước", desc: "<strong>Ống lượn gần & Quai Henle:</strong> Bơm Na⁺/K⁺-ATPase ở màng đáy bên tạo động lực tái hấp thu 65% Na⁺, Glucose và nước trở lại mao mạch quanh ống." }
      ]
    },
    NOI_TIET: {
      title: "Chương VI: Cơ chế Hormon gắn Thụ thể 3D",
      phases: [
        { name: "1. Hormon gắn Thụ thể màng", desc: "<strong>Cơ chế chất truyền tin thứ hai (Guyton Ch.75):</strong> Hormon peptid (vàng) gắn đặc hiệu vào thụ thể xuyên màng (xanh), hoạt hóa protein G và enzym Adenylyl Cyclase." },
        { name: "2. Hoạt hóa cAMP nội bào", desc: "<strong>Khuếch đại tín hiệu:</strong> ATP chuyển thành <strong>cAMP (tím)</strong> hoạt hóa Protein Kinase A, phosphoryl hóa các enzym đích gây đáp ứng sinh lý tế bào." }
      ]
    },
    SINH_DUC: {
      title: "Chương VII: Phát triển Nang noãn & Phóng noãn 3D",
      phases: [
        { name: "1. Nang noãn trưởng thành (FSH)", desc: "<strong>Giai đoạn nang noãn (Guyton Ch.82):</strong> Dưới tác dụng của FSH, tế bào hạt tăng sinh, tiết dịch nang và bài tiết Estrogen làm nội mạc tử cung tăng sinh." },
        { name: "2. Đỉnh LH & Phóng noãn", desc: "<strong>Đỉnh LH ngày 14:</strong> Nồng độ Estrogen cao gây feedback dương làm tăng vọt LH, phá vỡ thành nang giải phóng noãn bào vào vòi tử cung." }
      ]
    },
    THAN_KINH: {
      title: "Chương VIII: Dẫn truyền nhảy cóc & Khe Synap 3D",
      phases: [
        { name: "1. Xung điện nhảy cóc Eo Ranvier", desc: "<strong>Điện thế hoạt động (Guyton Ch.5):</strong> Dòng ion <strong>Na⁺ (vàng)</strong> ồ ạt vào kênh Na⁺ đóng mở theo điện thế tại các eo Ranvier không có bao Myelin, giúp xung truyền siêu tốc." },
        { name: "2. Giải phóng túi chất dẫn truyền", desc: "<strong>Truyền tin qua Synap (Guyton Ch.45):</strong> Ion Ca²⁺ đi vào cúc tận cùng làm hòa màng các túi synap, phóng thích Acetylcholin (xanh) gắn vào thụ thể màng sau." }
      ]
    }
  };

  function initCanvas() {
    const box = document.getElementById('sim3d-canvas');
    if (canvas) return;
    canvas = document.createElement('canvas');
    canvas.style.width = '100%';
    canvas.style.height = '100%';
    canvas.style.display = 'block';
    box.appendChild(canvas);
    ctx = canvas.getContext('2d');

    canvas.addEventListener('pointerdown', e => { isDrag = true; prevX = e.clientX; prevY = e.clientY; });
    window.addEventListener('pointerup', () => isDrag = false);
    window.addEventListener('pointermove', e => {
      if (!isDrag) return;
      rotY += (e.clientX - prevX) * 0.012;
      rotX += (e.clientY - prevY) * 0.012;
      prevX = e.clientX; prevY = e.clientY;
    });
    canvas.addEventListener('wheel', e => {
      e.preventDefault();
      zoom = Math.max(0.55, Math.min(2.0, zoom - e.deltaY * 0.001));
    }, { passive: false });
  }

  function project(x, y, z, w, h) {
    const cy = Math.cos(rotY), sy = Math.sin(rotY);
    const cx = Math.cos(rotX), sx = Math.sin(rotX);
    const x1 = x * cy - z * sy;
    const z1 = z * cy + x * sy;
    const y2 = y * cx - z1 * sx;
    const z2 = z1 * cx + y * sx;
    const fov = 420 * zoom;
    const scale = fov / (fov + z2 + 260);
    return { px: w / 2 + x1 * scale, py: h / 2 + y2 * scale, z: z2, s: scale };
  }

  function drawSphere(p, r, c1, c2) {
    const rad = Math.max(1.5, r * p.s);
    const g = ctx.createRadialGradient(p.px - rad * 0.3, p.py - rad * 0.3, rad * 0.1, p.px, p.py, rad);
    g.addColorStop(0, c1);
    g.addColorStop(1, c2);
    ctx.beginPath();
    ctx.arc(p.px, p.py, rad, 0, Math.PI * 2);
    ctx.fillStyle = g;
    ctx.fill();
  }

  function renderFrame(t) {
    const box = document.getElementById('sim3d-canvas');
    const w = canvas.width = box.clientWidth || 600;
    const h = canvas.height = box.clientHeight || 340;
    ctx.fillStyle = '#050a14';
    ctx.fillRect(0, 0, w, h);

    // Lưới tọa độ 3D nền
    ctx.strokeStyle = 'rgba(56, 189, 248, 0.12)';
    ctx.lineWidth = 1;
    for (let g = -140; g <= 140; g += 35) {
      const a = project(g, 90, -140, w, h), b = project(g, 90, 140, w, h);
      ctx.beginPath(); ctx.moveTo(a.px, a.py); ctx.lineTo(b.px, b.py); ctx.stroke();
      const c = project(-140, 90, g, w, h), d = project(140, 90, g, w, h);
      ctx.beginPath(); ctx.moveTo(c.px, c.py); ctx.lineTo(d.px, d.py); ctx.stroke();
    }

    const items = [];
    if (currentCode === 'MAU') {
      for (let i = 0; i < 42; i++) {
        const isPlat = i % 4 === 0;
        let x = ((i * 37 + t * (isPlat ? 55 : 85)) % 280) - 140;
        let y = Math.sin(i * 1.7) * 55;
        let z = Math.cos(i * 2.3) * 55;
        if (currentPhase === 1 && isPlat) { x *= 0.22; y *= 0.22; z *= 0.22; }
        items.push({ x, y, z, r: isPlat ? 7 : 13, c1: isPlat ? '#fef08a' : '#ff6b6b', c2: isPlat ? '#d97706' : '#991b1b' });
      }
      if (currentPhase === 1) {
        ctx.strokeStyle = 'rgba(56, 189, 248, 0.75)';
        ctx.lineWidth = 2.2;
        for (let k = 0; k < 14; k++) {
          const p1 = project(Math.sin(k) * 55, Math.cos(k * 2) * 55, Math.sin(k * 3) * 55, w, h);
          const p2 = project(-Math.cos(k) * 55, -Math.sin(k) * 55, Math.cos(k * 2) * 55, w, h);
          ctx.beginPath(); ctx.moveTo(p1.px, p1.py); ctx.lineTo(p2.px, p2.py); ctx.stroke();
        }
      }
    } else if (currentCode === 'TIM_MACH') {
      const beat = currentPhase === 0 ? 1 - 0.22 * Math.abs(Math.sin(t * 4.5)) : 1 + 0.1 * Math.sin(t * 2);
      for (let lat = -60; lat <= 60; lat += 20) {
        for (let lon = 0; lon < 360; lon += 24) {
          const rad = (lon * Math.PI) / 180;
          const rRing = Math.cos((lat * Math.PI) / 180) * 75 * beat;
          items.push({
            x: Math.cos(rad) * rRing, y: lat * 1.25 * beat, z: Math.sin(rad) * rRing,
            r: 8, c1: '#fda4af', c2: '#be123c'
          });
        }
      }
      for (let j = 0; j < 18; j++) {
        const flowY = currentPhase === 0 ? -((j * 25 + t * 140) % 180) : ((j * 25 + t * 50) % 140) - 90;
        items.push({ x: Math.sin(j) * 18, y: flowY, z: Math.cos(j) * 18, r: 6.5, c1: '#fef08a', c2: '#ea580c' });
      }
    } else if (currentCode === 'HO_HAP') {
      const breath = 1 + 0.15 * Math.sin(t * 2.5);
      for (let i = 0; i < 45; i++) {
        const isO2 = i < 23;
        const ang = (i / 23) * Math.PI * 2 + t * 0.4;
        const dist = isO2
          ? (currentPhase === 0 ? 35 + ((t * 45 + i * 11) % 75) : 45 * breath)
        if (currentPhase === 1 && isPlat) { x *= 0.22; y *= 0.22; z *= 0.22; }
        items.push({ x, y, z, r: isPlat ? 7 : 13, c1: isPlat ? '#fef08a' : '#ff6b6b', c2: isPlat ? '#d97706' : '#991b1b' });
      }
      if (currentPhase === 1) {
        ctx.strokeStyle = 'rgba(56, 189, 248, 0.75)';
        ctx.lineWidth = 2.2;
        for (let k = 0; k < 14; k++) {
          const p1 = project(Math.sin(k) * 55, Math.cos(k * 2) * 55, Math.sin(k * 3) * 55, w, h);
          const p2 = project(-Math.cos(k) * 55, -Math.sin(k) * 55, Math.cos(k * 2) * 55, w, h);
          ctx.beginPath(); ctx.moveTo(p1.px, p1.py); ctx.lineTo(p2.px, p2.py); ctx.stroke();
        }
      }
    } else if (currentCode === 'TIM_MACH') {
      const beat = currentPhase === 0 ? 1 - 0.22 * Math.abs(Math.sin(t * 4.5)) : 1 + 0.1 * Math.sin(t * 2);
      for (let lat = -60; lat <= 60; lat += 20) {
        for (let lon = 0; lon < 360; lon += 24) {
          const rad = (lon * Math.PI) / 180;
          const rRing = Math.cos((lat * Math.PI) / 180) * 75 * beat;
          items.push({
            x: Math.cos(rad) * rRing, y: lat * 1.25 * beat, z: Math.sin(rad) * rRing,
            r: 8, c1: '#fda4af', c2: '#be123c'
          });
        }
      }
      for (let j = 0; j < 18; j++) {
        const flowY = currentPhase === 0 ? -((j * 25 + t * 140) % 180) : ((j * 25 + t * 50) % 140) - 90;
        items.push({ x: Math.sin(j) * 18, y: flowY, z: Math.cos(j) * 18, r: 6.5, c1: '#fef08a', c2: '#ea580c' });
      }
    } else if (currentCode === 'HO_HAP') {
      const breath = 1 + 0.15 * Math.sin(t * 2.5);
      for (let i = 0; i < 45; i++) {
        const isO2 = i < 23;
        const ang = (i / 23) * Math.PI * 2 + t * 0.4;
        const dist = isO2
          ? (currentPhase === 0 ? 35 + ((t * 45 + i * 11) % 75) : 45 * breath)
          : (currentPhase === 1 ? 110 - ((t * 45 + i * 11) % 75) : 105);
        items.push({
          x: Math.cos(ang) * dist, y: Math.sin(i * 1.3 + t) * 45, z: Math.sin(ang) * dist,
          r: 8.5, c1: isO2 ? '#fca5a5' : '#bae6fd', c2: isO2 ? '#dc2626' : '#0284c7'
        });
      }
    } else if (currentCode === 'THAN_KINH') {
      const nodes = [-120, -60, 0, 60, 120];
      const activeNode = nodes[Math.floor((t * 4) % nodes.length)];
      for (let x = -140; x <= 140; x += 14) {
        const isMyelin = Math.abs(x % 60) > 12 && x < 125;
        const isPulse = currentPhase === 0 && Math.abs(x - activeNode) < 16;
        items.push({
          x, y: 0, z: 0,
          r: isPulse ? 22 : (isMyelin ? 16 : 8),
          c1: isPulse ? '#fef08a' : (isMyelin ? '#7dd3fc' : '#fde047'),
          c2: isPulse ? '#eab308' : (isMyelin ? '#0369a1' : '#ca8a04')
        });
      }
      if (currentPhase === 1) {
        for (let k = 0; k < 20; k++) {
          const sx = 130 + ((t * 40 + k * 7) % 45);
          items.push({ x: sx, y: Math.sin(k * 2.1) * 38, z: Math.cos(k * 1.7) * 38, r: 6.5, c1: '#6ee7b7', c2: '#059669' });
        }
      }
    } else {
      const palette = {
        TIEU_HOA: ['#fcd34d', '#d97706'],
        TIET_NIEU: ['#67e8f9', '#0e7490'],
        NOI_TIET: ['#d8b4fe', '#7e22ce'],
        SINH_DUC: ['#f9a8d4', '#be185d']
      }[currentCode] || ['#7dd3fc', '#0369a1'];

      for (let i = 0; i < 48; i++) {
        const a = (i / 48) * Math.PI * 4 + t * 0.6;
        const wave = Math.sin(a * 2 + t * (currentPhase === 0 ? 3 : -3)) * 28;
        const r = 68 + wave;
        items.push({
          x: Math.cos(a) * r, y: (i - 24) * 3.8, z: Math.sin(a) * r,
          r: i % 3 === 0 ? 11 : 7.5,
          c1: i % 3 === 0 ? '#fef08a' : palette[0],
          c2: i % 3 === 0 ? '#ca8a04' : palette[1]
        });
      }
    }

    const projected = items.map(it => ({ ...it, p: project(it.x, it.y, it.z, w, h) }));
    projected.sort((a, b) => b.p.z - a.p.z);
    projected.forEach(it => drawSphere(it.p, it.r, it.c1, it.c2));
  }

  function loop(ms) {
    animId = requestAnimationFrame(loop);
    if (!isPaused) {
      if (!isDrag) rotY += 0.008;
      renderFrame(ms * 0.001);
    }
  }

  function setPhase(idx, sc) {
    currentPhase = idx;
    document.querySelectorAll('#sim3d-phases button').forEach((b, i) => {
      b.style.background = i === idx ? 'var(--ac)' : 'rgba(255,255,255,.06)';
      b.style.color = i === idx ? '#080d17' : 'var(--tx)';
    });
    document.getElementById('sim3d-desc').innerHTML = sc.phases[idx].desc;
    if (isPaused) renderFrame(performance.now() * 0.001);
  }

  window.openSim3D = function (code) {
    currentCode = code || 'MAU';
    const sc = SCENARIOS[currentCode] || SCENARIOS.MAU;
    document.getElementById('sim3d-title').textContent = sc.title;
    document.getElementById('sim3d-modal').classList.remove('hidden');
    initCanvas();

    const phBox = document.getElementById('sim3d-phases');
    phBox.innerHTML = sc.phases.map((p, i) => `<button class="btn-ghost" data-p="${i}">${p.name}</button>`).join('');
    phBox.querySelectorAll('button').forEach(b => b.addEventListener('click', () => setPhase(Number(b.dataset.p), sc)));
    setPhase(0, sc);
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

with open(os.path.join(WEB_DIR, "sim3d.js"), "w", encoding="utf-8") as f:
    f.write(SIM3D_NATIVE)

print("🎉 Đã nâng cấp động cơ 3D thuần 100% (không phụ thuộc thư viện ngoài)!")
