(function () {
  let scene, camera, renderer, animId, isPaused = false;
  let rotX = 0.25, rotY = 0.3, isDrag = false, prevX = 0, prevY = 0, zoom = 11;
  let activeGroup = null, updateFn = null, currentPhase = 0;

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

  function initThree() {
    const box = document.getElementById('sim3d-canvas');
    if (renderer) return;
    scene = new THREE.Scene();
    scene.background = new THREE.Color(0x050a14);
    camera = new THREE.PerspectiveCamera(45, box.clientWidth / box.clientHeight, 0.1, 100);
    camera.position.set(0, 2, zoom);

    renderer = new THREE.WebGLRenderer({ antialias: true });
    renderer.setSize(box.clientWidth, box.clientHeight);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    box.appendChild(renderer.domElement);

    scene.add(new THREE.AmbientLight(0xffffff, 0.65));
    const dir1 = new THREE.DirectionalLight(0x38bdf8, 1.1);
    dir1.position.set(6, 10, 8);
    scene.add(dir1);
    const dir2 = new THREE.DirectionalLight(0xf43f5e, 0.7);
    dir2.position.set(-6, -5, -6);
    scene.add(dir2);

    const dom = renderer.domElement;
    dom.addEventListener('pointerdown', e => { isDrag = true; prevX = e.clientX; prevY = e.clientY; });
    window.addEventListener('pointerup', () => isDrag = false);
    window.addEventListener('pointermove', e => {
      if (!isDrag) return;
      rotY += (e.clientX - prevX) * 0.01;
      rotX += (e.clientY - prevY) * 0.01;
      prevX = e.clientX; prevY = e.clientY;
    });
    dom.addEventListener('wheel', e => {
      e.preventDefault();
      zoom = Math.max(5, Math.min(20, zoom + e.deltaY * 0.008));
      camera.position.z = zoom;
    }, { passive: false });
  }

  function buildModel(code) {
    if (activeGroup) scene.remove(activeGroup);
    activeGroup = new THREE.Group();
    scene.add(activeGroup);

    const mkMat = (hex, op = 1) => new THREE.MeshPhongMaterial({ color: hex, transparent: op < 1, opacity: op, shininess: 80 });
    const particles = [];

    if (code === 'MAU') {
      const tube = new THREE.Mesh(new THREE.CylinderGeometry(2.4, 2.4, 10, 32, 1, true), mkMat(0xef4444, 0.22));
      tube.rotation.z = Math.PI / 2;
      activeGroup.add(tube);
      for (let i = 0; i < 38; i++) {
        const isPlatelet = i % 4 === 0;
        const m = new THREE.Mesh(
          isPlatelet ? new THREE.OctahedronGeometry(0.25) : new THREE.CylinderGeometry(0.45, 0.45, 0.16, 20),
          mkMat(isPlatelet ? 0xfbbf24 : 0xdc2626)
        );
        m.position.set((Math.random() - 0.5) * 9, (Math.random() - 0.5) * 3, (Math.random() - 0.5) * 3);
        m.userData = { spd: 0.03 + Math.random() * 0.04, isPlatelet };
        activeGroup.add(m);
        particles.push(m);
      }
      const net = new THREE.Group();
      for (let i = 0; i < 14; i++) {
        const strand = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 4.2, 8), mkMat(0x38bdf8, 0.85));
        strand.rotation.set(Math.random() * 3, Math.random() * 3, Math.random() * 3);
        net.add(strand);
      }
      activeGroup.add(net);
      updateFn = t => {
        net.visible = currentPhase === 1;
        particles.forEach(p => {
          if (currentPhase === 1 && p.userData.isPlatelet) {
            p.position.lerp(new THREE.Vector3(0, 0, 0), 0.05);
          } else {
            p.position.x += p.userData.spd;
            if (p.position.x > 4.8) p.position.x = -4.8;
            p.rotation.x += 0.02;
          }
        });
      };
    } else if (code === 'TIM_MACH') {
      const lv = new THREE.Mesh(new THREE.SphereGeometry(2.1, 32, 24), mkMat(0xe11d48, 0.75));
      lv.scale.set(0.85, 1.35, 0.85);
      const aorta = new THREE.Mesh(new THREE.CylinderGeometry(0.75, 0.75, 4, 24), mkMat(0xf43f5e, 0.5));
      aorta.position.set(0.6, 2.8, 0);
      const valve = new THREE.Mesh(new THREE.TorusGeometry(0.65, 0.12, 16, 32), mkMat(0xfbbf24));
      valve.position.set(0.6, 1.8, 0);
      valve.rotation.x = Math.PI / 2;
      activeGroup.add(lv, aorta, valve);
      for (let i = 0; i < 30; i++) {
        const drop = new THREE.Mesh(new THREE.SphereGeometry(0.18, 12, 12), mkMat(0xff4d6d));
        drop.position.set(0.6 + (Math.random() - 0.5) * 0.6, -1 + Math.random() * 5, (Math.random() - 0.5) * 0.6);
        activeGroup.add(drop);
        particles.push(drop);
      }
      updateFn = t => {
        const s = currentPhase === 0 ? 1 - 0.16 * Math.abs(Math.sin(t * 4)) : 1 + 0.08 * Math.sin(t * 2);
        lv.scale.set(0.85 * s, 1.35 * s, 0.85 * s);
        valve.scale.setScalar(currentPhase === 0 ? 1.15 : 0.45);
        particles.forEach(p => {
          p.position.y += currentPhase === 0 ? 0.09 : 0.015;
          if (p.position.y > 4.5) p.position.y = -1.5;
        });
      };
    } else if (code === 'HO_HAP') {
      const alv = new THREE.Mesh(new THREE.SphereGeometry(2.5, 32, 24), mkMat(0xfb7185, 0.25));
      const cap = new THREE.Mesh(new THREE.TorusGeometry(3.1, 0.35, 16, 48), mkMat(0xef4444, 0.45));
      cap.rotation.x = Math.PI / 2;
      activeGroup.add(alv, cap);
      for (let i = 0; i < 36; i++) {
        const isO2 = i < 18;
        const g = new THREE.Mesh(new THREE.SphereGeometry(0.17, 12, 12), mkMat(isO2 ? 0xff3b30 : 0x38bdf8));
        const ang = (i / 18) * Math.PI * 2;
        g.userData = { isO2, ang, r: isO2 ? 0.8 + Math.random() * 1.2 : 3.1 };
        activeGroup.add(g);
        particles.push(g);
      }
      updateFn = t => {
        alv.scale.setScalar(1 + 0.12 * Math.sin(t * 2.5));
        particles.forEach(p => {
          if (p.userData.isO2) {
            p.userData.r += currentPhase === 0 ? 0.025 : 0.005;
            if (p.userData.r > 3.2) p.userData.r = 0.5;
          } else {
            p.userData.r -= currentPhase === 1 ? 0.025 : 0.005;
            if (p.userData.r < 0.5) p.userData.r = 3.2;
          }
          p.position.set(Math.cos(p.userData.ang + t * 0.4) * p.userData.r, Math.sin(t * 2 + p.userData.ang) * 0.5, Math.sin(p.userData.ang + t * 0.4) * p.userData.r);
        });
      };
    } else if (code === 'THAN_KINH') {
      const axon = new THREE.Mesh(new THREE.CylinderGeometry(0.32, 0.32, 10, 20), mkMat(0xfde047));
      axon.rotation.z = Math.PI / 2;
      activeGroup.add(axon);
      [-3.2, -1.1, 1.1, 3.2].forEach(x => {
        const myelin = new THREE.Mesh(new THREE.CylinderGeometry(0.72, 0.72, 1.65, 24), mkMat(0x38bdf8, 0.65));
        myelin.rotation.z = Math.PI / 2;
        myelin.position.x = x;
        activeGroup.add(myelin);
      });
      const pulse = new THREE.Mesh(new THREE.SphereGeometry(0.95, 20, 20), mkMat(0xfacc15, 0.85));
      activeGroup.add(pulse);
      for (let i = 0; i < 20; i++) {
        const nt = new THREE.Mesh(new THREE.SphereGeometry(0.14, 10, 10), mkMat(0x10b981));
        nt.position.set(5.1, (Math.random() - 0.5) * 1.4, (Math.random() - 0.5) * 1.4);
        activeGroup.add(nt);
        particles.push(nt);
      }
      updateFn = t => {
        const nodes = [-4.2, -2.15, 0, 2.15, 4.2];
        const idxNode = Math.floor((t * 3.5) % nodes.length);
        pulse.position.x = nodes[idxNode];
        pulse.visible = currentPhase === 0;
        particles.forEach(p => {
          p.visible = currentPhase === 1;
          p.position.x += 0.03;
          if (p.position.x > 6.3) p.position.x = 5.0;
        });
      };
    } else {
      // Mô hình 3D tổng quát cho Tiêu hóa, Tiết niệu, Nội tiết, Sinh dục
      const coreColor = { TIEU_HOA: 0xf59e0b, TIET_NIEU: 0x06b6d4, NOI_TIET: 0xa855f7, SINH_DUC: 0xec4899 }[code] || 0x38bdf8;
      const core = new THREE.Mesh(new THREE.TorusKnotGeometry(1.7, 0.45, 96, 16), mkMat(coreColor, 0.82));
      activeGroup.add(core);
      for (let i = 0; i < 32; i++) {
        const ion = new THREE.Mesh(new THREE.SphereGeometry(0.16, 12, 12), mkMat(i % 2 === 0 ? 0xfbbf24 : 0x34d399));
        const a = (i / 32) * Math.PI * 2;
        ion.userData = { a, r: 2.2 + (i % 3) * 0.5 };
        activeGroup.add(ion);
        particles.push(ion);
      }
      updateFn = t => {
        core.rotation.y = t * 0.5;
        core.scale.setScalar(1 + (currentPhase === 0 ? 0.08 : 0.15) * Math.sin(t * 3));
        particles.forEach((p, idx) => {
          const dir = currentPhase === 0 ? 1 : -1;
          const ang = p.userData.a + t * 0.8 * dir;
          const rad = p.userData.r + 0.4 * Math.sin(t * 2 + idx);
          p.position.set(Math.cos(ang) * rad, Math.sin(t * 1.5 + idx) * 1.4, Math.sin(ang) * rad);
        });
      };
    }
  }

  function animate(ms) {
    animId = requestAnimationFrame(animate);
    const t = ms * 0.001;
    if (!isPaused) {
      if (!isDrag) rotY += 0.004;
      if (updateFn) updateFn(t);
    }
    if (activeGroup) {
      activeGroup.rotation.x = rotX;
      activeGroup.rotation.y = rotY;
    }
    if (renderer && scene && camera) renderer.render(scene, camera);
  }

  function setPhase(idx, sc) {
    currentPhase = idx;
    document.querySelectorAll('#sim3d-phases button').forEach((b, i) => {
      b.style.background = i === idx ? 'var(--ac)' : 'rgba(255,255,255,.06)';
      b.style.color = i === idx ? '#080d17' : 'var(--tx)';
    });
    document.getElementById('sim3d-desc').innerHTML = sc.phases[idx].desc;
  }

  window.openSim3D = function (code) {
    const sc = SCENARIOS[code] || SCENARIOS.MAU;
    document.getElementById('sim3d-title').textContent = sc.title;
    document.getElementById('sim3d-modal').classList.remove('hidden');
    initThree();
    setTimeout(() => {
      const box = document.getElementById('sim3d-canvas');
      const w = box.clientWidth || window.innerWidth - 48;
      const h = box.clientHeight || 320;
      if (renderer && camera) {
        renderer.setSize(w, h);
        camera.aspect = w / h;
        camera.updateProjectionMatrix();
      }
    }, 60);

    const phBox = document.getElementById('sim3d-phases');
    phBox.innerHTML = sc.phases.map((p, i) => `<button class="btn-ghost" data-p="${i}">${p.name}</button>`).join('');
    phBox.querySelectorAll('button').forEach(b => b.addEventListener('click', () => setPhase(Number(b.dataset.p), sc)));
    setPhase(0, sc);
    buildModel(code);
    cancelAnimationFrame(animId);
    animate(0);
  };

  document.getElementById('btn-close-3d').addEventListener('click', () => {
    cancelAnimationFrame(animId);
    document.getElementById('sim3d-modal').classList.add('hidden');
  });

  function animate(ms) {
    animId = requestAnimationFrame(animate);
    const t = ms * 0.001;
    if (!isPaused) {
      if (!isDrag) rotY += 0.004;
      if (updateFn) updateFn(t);
    }
    if (activeGroup) {
      activeGroup.rotation.x = rotX;
      activeGroup.rotation.y = rotY;
    }
    if (renderer && scene && camera) renderer.render(scene, camera);
  }

  function setPhase(idx, sc) {
    currentPhase = idx;
    document.querySelectorAll('#sim3d-phases button').forEach((b, i) => {
      b.style.background = i === idx ? 'var(--ac)' : 'rgba(255,255,255,.06)';
      b.style.color = i === idx ? '#080d17' : 'var(--tx)';
    });
    document.getElementById('sim3d-desc').innerHTML = sc.phases[idx].desc;
  }

  window.openSim3D = function (code) {
    const sc = SCENARIOS[code] || SCENARIOS.MAU;
    document.getElementById('sim3d-title').textContent = sc.title;
    document.getElementById('sim3d-modal').classList.remove('hidden');
    initThree();
    setTimeout(() => {
      const box = document.getElementById('sim3d-canvas');
      const w = box.clientWidth || window.innerWidth - 48;
      const h = box.clientHeight || 320;
      if (renderer && camera) {
        renderer.setSize(w, h);
        camera.aspect = w / h;
        camera.updateProjectionMatrix();
      }
    }, 60);

    const phBox = document.getElementById('sim3d-phases');
    phBox.innerHTML = sc.phases.map((p, i) => `<button class="btn-ghost" data-p="${i}">${p.name}</button>`).join('');
    phBox.querySelectorAll('button').forEach(b => b.addEventListener('click', () => setPhase(Number(b.dataset.p), sc)));
    setPhase(0, sc);
    buildModel(code);
    cancelAnimationFrame(animId);
    animate(0);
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
