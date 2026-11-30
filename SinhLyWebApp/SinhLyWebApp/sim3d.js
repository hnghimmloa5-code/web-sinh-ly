(function () {
  let canvas, ctx, animId, isPaused = false;
  let rotX = 0.25, rotY = 0.35, isDrag = false, prevX = 0, prevY = 0, zoom = 1.05;
  let currentCode = 'TIM_MACH', currentSub = 0, currentPhase = 0;

  const LIBRARY = {
    MAU: [
      {
        name: "1. Đông cầm máu & Lưới Fibrin",
        phases: [
          { name: "Pha 1: Kết tập tiểu cầu", desc: "<strong>Cầm máu kỳ đầu (Guyton Ch.37):</strong> Tiểu cầu (vàng) bám dính collagen dưới nội mô tổn thương, phóng thích ADP & Thromboxane A2 gắn thụ thể P2Y12/TP tạo nút tiểu cầu." },
          { name: "Pha 2: Hình thành lưới Fibrin", desc: "<strong>Đông máu huyết tương:</strong> Thrombin cắt Fibrinogen thành sợi <strong>Fibrin (xanh ngọc)</strong> đan mạng lưới 3D giam giữ hồng cầu đĩa lõm hai mặt (đỏ) tạo cục máu đông bền vững." }
        ]
      },
      {
        name: "2. Phản ứng nhóm máu ABO",
        phases: [
          { name: "Pha 1: Tương thích nhóm máu", desc: "<strong>Không ngưng kết:</strong> Hồng cầu lưu thông tự do do kháng thể huyết tương không khớp với kháng nguyên A/B trên màng hồng cầu." },
          { name: "Pha 2: Ngưng kết Kháng nguyên–Kháng thể", desc: "<strong>Tai biến truyền máu (Guyton Ch.36):</strong> Kháng thể IgM (vàng) gắn cầu nối các kháng nguyên trên màng hồng cầu làm chúng kết cụm lại thành đám." }
        ]
      }
    ],
    TIM_MACH: [
      {
        name: "1. Phản xạ Áp thụ cảm thể (Huyết áp)",
        phases: [
          { name: "Pha 1: Huyết áp tăng -> Căng Áp thụ cảm thể", desc: "<strong>Baroreceptor xoang cảnh & quai ĐMC (Guyton Ch.18):</strong> Huyết áp tăng làm căng thành mạch, kích thích <strong>áp thụ cảm thể (vàng)</strong> tăng tần số phát xung theo dây IX (Hering) & dây X về nhân bó đơn độc (NTS) ở hành não." },
          { name: "Pha 2: Ức chế Giao cảm -> Giãn mạch, Giảm HA", desc: "<strong>Đáp ứng điều hòa ngược âm:</strong> Hành não ức chế vùng co mạch C1 và kích thích nhân mơ hồ (phó giao cảm dây X), làm <strong>giãn tiểu động mạch</strong> và giảm nhịp tim đưa huyết áp về bình thường." }
        ]
      },
      {
        name: "2. Hệ Renin–Angiotensin–Aldosterone (RAAS)",
        phases: [
          { name: "Pha 1: Giảm HA thận -> Tiết Renin & Angiotensin II", desc: "<strong>Điều hòa huyết áp trung/dài hạn (Guyton Ch.19):</strong> Giảm áp suất tưới máu thận kích thích tế bào cận cầu thận tiết Renin -> tạo Angiotensin I -> men chuyển ACE ở phổi tạo <strong>Angiotensin II (đỏ)</strong>." },
          { name: "Pha 2: Angiotensin II gắn thụ thể AT1 & Aldosterone", desc: "<strong>Co mạch & Giữ muối nước:</strong> Angiotensin II gắn <strong>thụ thể AT1</strong> gây co mạnh tiểu động mạch (tăng tổng kháng lực ngoại vi TPR) và kích thích vỏ thượng thận tiết Aldosterone tái hấp thu Na⁺/H₂O." }
        ]
      },
      {
        name: "3. Chu chuyển tim & Đóng mở Van",
        phases: [
          { name: "Pha 1: Tâm thất thu (Tống máu)", desc: "<strong>Kỳ Tâm thất thu (Guyton Ch.9):</strong> Áp suất thất trái > 80 mmHg mở tung van động mạch chủ (vàng) đẩy máu lên động mạch; van 2 lá đóng kín tạo tiếng tim T1." },
          { name: "Pha 2: Tâm trương (Đổ đầy thất)", desc: "<strong>Kỳ Tâm trương:</strong> Van động mạch chủ đóng chặt ngăn máu trào ngược (tiếng tim T2), van nhĩ-thất mở cho máu từ tâm nhĩ đổ xuống tâm thất." }
        ]
      },
      {
        name: "4. Điện thế hoạt động Cơ tim",
        phases: [
          { name: "Pha 1: Khử cực nhanh (Kênh Na⁺ mở)", desc: "<strong>Pha 0 (Guyton Ch.10):</strong> Kênh Na⁺ nhanh đóng mở theo điện thế mở ồ ạt làm điện thế màng vọt từ -85 mV lên +20 mV." },
          { name: "Pha 2: Cao nguyên (Kênh Ca²⁺ chậm)", desc: "<strong>Pha 2 (Plateau):</strong> Ion Ca²⁺ đi vào qua kênh Ca²⁺ type L duy trì khử cực 0.2–0.3s, kích hoạt co cơ tim và ngăn hiện tượng co cứng (tetanus)." }
        ]
      }
    ],
    HO_HAP: [
      {
        name: "1. Trao đổi khí Phế nang – Mao mạch",
        phases: [
          { name: "Pha 1: Khuếch tán O₂ vào máu", desc: "<strong>Chênh lệch phân áp PO₂ (Guyton Ch.40):</strong> PO₂ phế nang (104 mmHg) > máu tĩnh mạch (40 mmHg) đẩy <strong>O₂ (đỏ)</strong> xuyên màng hô hấp gắn vào Hemoglobin." },
          { name: "Pha 2: Thải trừ CO₂ ra phế nang", desc: "<strong>Khuếch tán CO₂:</strong> PCO₂ máu tĩnh mạch (45 mmHg) > phế nang (40 mmHg) đẩy <strong>CO₂ (xanh dương)</strong> vào lòng phế nang thở ra ngoài." }
        ]
      },
      {
        name: "2. Hóa thụ cảm thể & Hiệu ứng Bohr",
        phases: [
          { name: "Pha 1: Hóa thụ cảm thể thể cảnh/thể chủ", desc: "<strong>Điều hòa hô hấp hóa học (Guyton Ch.42):</strong> Giảm PO₂ động mạch (< 60 mmHg) hoặc tăng CO₂/H⁺ kích thích <strong>hóa thụ cảm thể ngoại biên</strong> truyền xung theo dây IX, X tăng thông khí phế nang." },
          { name: "Pha 2: Hiệu ứng Bohr nhả O₂ tại mô", desc: "<strong>Đường cong phân ly Hb–O₂ dịch phải:</strong> Tại mô có pH giảm và PCO₂ tăng, ái lực Hb với O₂ giảm xuống giúp giải phóng tối đa O₂ cho tế bào." }
        ]
      }
    ],
    TIEU_HOA: [
      {
        name: "1. Nhu động & Hấp thu Na⁺–Glucose",
        phases: [
          { name: "Pha 1: Sóng nhu động đẩy thức ăn", desc: "<strong>Đám rối Auerbach (Guyton Ch.63):</strong> Vòng cơ trơn co thắt phía sau viên thức ăn (vàng) và giãn phía trước đẩy dưỡng trấp dọc ruột non." },
          { name: "Pha 2: Đồng vận chuyển SGLT1", desc: "<strong>Hấp thu tích cực thứ phát (Guyton Ch.66):</strong> Chất mang SGLT1 kéo đồng thời 2 ion Na⁺ và 1 Glucose qua màng đỉnh tế bào biểu mô ruột." }
        ]
      },
      {
        name: "2. Tế bào viền & Thụ thể H2 / M3 / CCK-B",
        phases: [
          { name: "Pha 1: Histamin, Gastrin, ACh gắn thụ thể", desc: "<strong>Kích thích tiết dịch vị (Guyton Ch.65):</strong> Histamin gắn thụ thể H2 (tăng cAMP), Gastrin gắn CCK-B và ACh gắn M3 (tăng Ca²⁺) hoạt hóa tế bào viền." },
          { name: "Pha 2: Bơm Proton H⁺/K⁺-ATPase tiết HCl", desc: "<strong>Bài tiết acid:</strong> Bơm H⁺/K⁺-ATPase đưa H⁺ vào lòng dạ dày kết hợp với Cl⁻ tạo HCl (pH ~ 0.8), đồng thời đưa HCO₃⁻ vào máu." }
        ]
      }
    ],
    TIET_NIEU: [
      {
        name: "1. Siêu lọc Cầu thận & Điều hòa GFR",
        phases: [
          { name: "Pha 1: Áp suất lọc hữu hiệu (+10 mmHg)", desc: "<strong>Động lực lọc (Guyton Ch.27):</strong> Áp suất thủy tĩnh mao mạch (60 mmHg) thắng áp suất keo (32 mmHg) + áp suất bao Bowman (18 mmHg) đẩy dịch lọc vào nang Bowman." },
          { name: "Pha 2: Feedback ống–cầu thận (Macula Densa)", desc: "<strong>Tự điều hòa GFR:</strong> Tế bào vết đặc (Macula densa) cảm nhận nồng độ NaCl dịch lọc, tiết Adenosine co tiểu động mạch đến hoặc Renin co tiểu động mạch đi." }
        ]
      },
      {
        name: "2. Tăng nồng độ ngược dòng & Thụ thể V2",
        phases: [
          { name: "Pha 1: Quai Henle tạo tủy thận ưu trương", desc: "<strong>Nhánh lên dày không thấm nước:</strong> Bơm Na⁺–K⁺–2Cl⁻ vận chuyển muối ra dịch kẽ tạo độ thẩm thấu tủy thận lên tới 1200 mOsm/L." },
          { name: "Pha 2: ADH gắn thụ thể V2 mở Aquaporin-2", desc: "<strong>Cô đặc nước tiểu (Guyton Ch.29):</strong> ADH gắn <strong>thụ thể V2</strong> làm hòa màng các kênh nước Aquaporin-2 vào màng đỉnh ống góp, tái hấp thu nước tối đa." }
        ]
      }
    ],
    NOI_TIET: [
      {
        name: "1. Thụ thể màng & Chất truyền tin cAMP",
        phases: [
          { name: "Pha 1: Hormon gắn thụ thể cặp Protein Gs", desc: "<strong>Truyền tin nội bào (Guyton Ch.75):</strong> Hormon peptid gắn thụ thể xuyên màng, hoạt hóa tiểu đơn vị Gs kích thích Adenylyl Cyclase." },
          { name: "Pha 2: Tạo cAMP & Hoạt hóa Protein Kinase A", desc: "<strong>Khuếch đại tín hiệu:</strong> ATP chuyển thành <strong>cAMP (tím)</strong> hoạt hóa PKA gây phosphoryl hóa chuỗi enzym đích." }
        ]
      },
      {
        name: "2. Hormon Steroid & Thụ thể nhân",
        phases: [
          { name: "Pha 1: Khuếch tán xuyên màng lipid", desc: "<strong>Bản chất tan trong mỡ:</strong> Cortisol / Aldosterone / Testosterone đi xuyên lớp kép phospholipid gắn thụ thể bào tương/nhân." },
          { name: "Pha 2: Gắn ADN & Phiên mã mRNA", desc: "<strong>Đáp ứng gen (Guyton Ch.75):</strong> Phức hợp Hormon–Thụ thể gắn vùng HRE trên ADN kích thích tổng hợp protein chức năng mới." }
        ]
      }
    ],
    SINH_DUC: [
      {
        name: "1. Nang noãn & Đỉnh LH Phóng noãn",
        phases: [
          { name: "Pha 1: Nang noãn phát triển (Thụ thể FSH)", desc: "<strong>Nửa đầu chu kỳ (Guyton Ch.82):</strong> FSH gắn thụ thể tế bào hạt kích thích phát triển nang noãn và bài tiết Estrogen." },
          { name: "Pha 2: Đỉnh LH vỡ nang phóng noãn", desc: "<strong>Ngày thứ 14:</strong> Feedback dương của Estrogen tạo đỉnh LH làm vỡ thành nang giải phóng noãn bào vào vòi tử cung." }
        ]
      },
      {
        name: "2. Trục Hạ đồi–Yên–Tinh hoàn",
        phases: [
          { name: "Pha 1: Xung GnRH kích thích FSH & LH", desc: "<strong>Điều hòa sinh tinh (Guyton Ch.81):</strong> LH gắn thụ thể tế bào Leydig tiết Testosterone; FSH gắn tế bào Sertoli nuôi dưỡng tinh trùng." },
          { name: "Pha 2: Feedback âm Testosterone & Inhibin", desc: "<strong>Cân bằng nội tiết:</strong> Testosterone ức chế ngược hạ đồi/tuyến yên; Inhibin từ tế bào Sertoli ức chế chọn lọc FSH." }
        ]
      }
    ],
    THAN_KINH: [
      {
        name: "1. Thụ cảm thể Adrenergic & Cholinergic",
        phases: [
          { name: "Pha 1: Thụ thể α1 (Co mạch) & β1 (Tăng nhịp tim)", desc: "<strong>Hệ Giao cảm (Guyton Ch.61):</strong> Noradrenalin gắn <strong>thụ thể α1</strong> (qua IP3/Ca²⁺) gây co cơ trơn mạch máu tăng huyết áp; gắn <strong>thụ thể β1</strong> (qua cAMP) tăng tần số nút xoang và lực co cơ tim." },
          { name: "Pha 2: Gắn ADN & Phiên mã mRNA", desc: "<strong>Đáp ứng gen (Guyton Ch.75):</strong> Phức hợp Hormon–Thụ thể gắn vùng HRE trên ADN kích thích tổng hợp protein chức năng mới." }
        ]
      }
    ],
    SINH_DUC: [
      {
        name: "1. Nang noãn & Đỉnh LH Phóng noãn",
        phases: [
          { name: "Pha 1: Nang noãn phát triển (Thụ thể FSH)", desc: "<strong>Nửa đầu chu kỳ (Guyton Ch.82):</strong> FSH gắn thụ thể tế bào hạt kích thích phát triển nang noãn và bài tiết Estrogen." },
          { name: "Pha 2: Đỉnh LH vỡ nang phóng noãn", desc: "<strong>Ngày thứ 14:</strong> Feedback dương của Estrogen tạo đỉnh LH làm vỡ thành nang giải phóng noãn bào vào vòi tử cung." }
        ]
      },
      {
        name: "2. Trục Hạ đồi–Yên–Tinh hoàn",
        phases: [
          { name: "Pha 1: Xung GnRH kích thích FSH & LH", desc: "<strong>Điều hòa sinh tinh (Guyton Ch.81):</strong> LH gắn thụ thể tế bào Leydig tiết Testosterone; FSH gắn tế bào Sertoli nuôi dưỡng tinh trùng." },
          { name: "Pha 2: Feedback âm Testosterone & Inhibin", desc: "<strong>Cân bằng nội tiết:</strong> Testosterone ức chế ngược hạ đồi/tuyến yên; Inhibin từ tế bào Sertoli ức chế chọn lọc FSH." }
        ]
      }
    ],
    THAN_KINH: [
      {
        name: "1. Thụ cảm thể Adrenergic & Cholinergic",
        phases: [
          { name: "Pha 1: Thụ thể α1 (Co mạch) & β1 (Tăng nhịp tim)", desc: "<strong>Hệ Giao cảm (Guyton Ch.61):</strong> Noradrenalin gắn <strong>thụ thể α1</strong> (qua IP3/Ca²⁺) gây co cơ trơn mạch máu tăng huyết áp; gắn <strong>thụ thể β1</strong> (qua cAMP) tăng tần số nút xoang và lực co cơ tim." },
          { name: "Pha 2: Thụ thể β2 (Giãn mạch/PQ) & M2 (Chậm tim)", desc: "<strong>Cân bằng đối kháng:</strong> Adrenalin gắn <strong>thụ thể β2</strong> làm giãn phế quản & giãn mạch cơ vân; Acetylcholin phó giao cảm gắn <strong>thụ thể M2</strong> mở kênh K⁺ làm chậm nhịp tim." }
        ]
      },
      {
        name: "2. Dẫn truyền nhảy cóc & Khe Synap",
        phases: [
          { name: "Pha 1: Xung điện nhảy cóc Eo Ranvier", desc: "<strong>Tốc độ dẫn truyền tới 100 m/s (Guyton Ch.5):</strong> Bao Myelin cách điện buộc dòng Na⁺ khử cực nhảy vọt qua các eo Ranvier." },
          { name: "Pha 2: Ion Ca²⁺ & Phóng thích túi Synap", desc: "<strong>Truyền tin qua Synap (Guyton Ch.45):</strong> Ion Ca²⁺ đi vào cúc tận cùng làm túi synap hòa màng, giải phóng chất dẫn truyền gắn thụ thể màng sau." }
        ]
      },
      {
        name: "3. Cơ chế trượt sợi Co cơ vân (Actin–Myosin)",
        phases: [
          { name: "Pha 1: Ca²⁺ gắn Troponin C bộc lộ Actin", desc: "<strong>Kích thích – Co cơ (Guyton Ch.6):</strong> Ca²⁺ từ lưới cơ tương gắn Troponin C kéo Tropomyosin khỏi vị trí hoạt động trên sợi Actin." },
          { name: "Pha 2: Cầu nối Myosin kéo trượt (Thủy phân ATP)", desc: "<strong>Chu kỳ cầu nối ngang:</strong> Đầu Myosin gập góc 45° kéo sợi Actin trượt vào trung tâm đĩa A làm ngắn đơn vị co cơ Sarcomere." }
        ]
      }
    ]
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
      zoom = Math.max(0.55, Math.min(2.1, zoom - e.deltaY * 0.001));
    }, { passive: false });
  }

  function project(x, y, z, w, h) {
    const cy = Math.cos(rotY), sy = Math.sin(rotY);
    const cx = Math.cos(rotX), sx = Math.sin(rotX);
    const x1 = x * cy - z * sy;
    const z1 = z * cy + x * sy;
    const y2 = y * cx - z1 * sx;
    const z2 = z1 * cx + y * sx;
    const fov = 440 * zoom;
    const scale = fov / (fov + z2 + 270);
    return { px: w / 2 + x1 * scale, py: h / 2 + y2 * scale, z: z2, s: scale };
  }

  function drawNode(p, r, c1, c2, label, glow) {
    const rad = Math.max(2, r * p.s);
    if (glow) {
      ctx.save();
      ctx.shadowColor = c1;
      ctx.shadowBlur = 14 * p.s;
    }
    const g = ctx.createRadialGradient(p.px - rad * 0.3, p.py - rad * 0.3, rad * 0.1, p.px, p.py, rad);
    g.addColorStop(0, c1);
    g.addColorStop(1, c2);
    ctx.beginPath();
    ctx.arc(p.px, p.py, rad, 0, Math.PI * 2);
    ctx.fillStyle = g;
    ctx.fill();
    if (glow) ctx.restore();

    if (label && p.s > 0.65) {
      ctx.font = `bold ${Math.max(10, Math.round(11 * p.s))}px system-ui, sans-serif`;
      ctx.fillStyle = '#f8fafc';
      ctx.textAlign = 'center';
      ctx.fillText(label, p.px, p.py - rad - 5);
    }
  }

  function drawTube(pts, color, width, w, h) {
    if (pts.length < 2) return;
    ctx.save();
    ctx.strokeStyle = color;
    ctx.lineWidth = width;
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';
    ctx.beginPath();
    pts.forEach((pt, idx) => {
      const p = project(pt.x, pt.y, pt.z, w, h);
      if (idx === 0) ctx.moveTo(p.px, p.py);
      else ctx.lineTo(p.px, p.py);
    });
    ctx.stroke();
    ctx.restore();
  }

  function renderFrame(t) {
    const box = document.getElementById('sim3d-canvas');
    const w = canvas.width = box.clientWidth || 620;
    const h = canvas.height = box.clientHeight || 340;
    ctx.fillStyle = '#050a14';
    ctx.fillRect(0, 0, w, h);

    // Sàn lưới 3D y khoa
    ctx.strokeStyle = 'rgba(56, 189, 248, 0.09)';
    ctx.lineWidth = 1;
    for (let g = -150; g <= 150; g += 30) {
      const a = project(g, 95, -150, w, h), b = project(g, 95, 150, w, h);
      ctx.beginPath(); ctx.moveTo(a.px, a.py); ctx.lineTo(b.px, b.py); ctx.stroke();
      const c = project(-150, 95, g, w, h), d = project(150, 95, g, w, h);
      ctx.beginPath(); ctx.moveTo(c.px, c.py); ctx.lineTo(d.px, d.py); ctx.stroke();
    }

    const items = [];

    // 1. MÔ HÌNH ĐẶC BIỆT: PHẢN XẠ ÁP THỤ CẢM THỂ & HUYẾT ÁP
    if (currentCode === 'TIM_MACH' && currentSub === 0) {
      const vesselR = currentPhase === 0 ? 52 + 8 * Math.sin(t * 5) : 68;
      // Ống động mạch cảnh / quai ĐMC 3D
      for (let x = -130; x <= 130; x += 26) {
        for (let a = 0; a < 360; a += 30) {
          const rad = (a * Math.PI) / 180;
          items.push({
            x, y: Math.cos(rad) * vesselR, z: Math.sin(rad) * vesselR,
            r: 5, c1: 'rgba(244,63,94,0.55)', c2: 'rgba(136,19,55,0.2)'
          });
        }
      }
      // Áp thụ cảm thể (Baroreceptors) gắn trên thành mạch
      items.push({ x: -35, y: -vesselR, z: 0, r: 15, c1: '#fef08a', c2: '#d97706', label: 'Baroreceptor (Xoang cảnh)', glow: true });
      items.push({ x: 35, y: vesselR, z: 0, r: 15, c1: '#fef08a', c2: '#d97706', label: 'Baroreceptor (Quai ĐMC)', glow: true });
      // Trung tâm vận mạch hành não (NTS)
      items.push({ x: 0, y: -115, z: 0, r: 22, c1: '#7dd3fc', c2: '#0369a1', label: 'Hành não (NTS / C1)', glow: true });
      // Đường dẫn truyền xung thần kinh dây IX, X
      drawTube([{ x: -35, y: -vesselR, z: 0 }, { x: 0, y: -115, z: 0 }], '#facc15', 2.5, w, h);
      drawTube([{ x: 35, y: vesselR, z: 0 }, { x: 0, y: -115, z: 0 }], '#38bdf8', 2.5, w, h);

      // Xung điện thế chạy dọc dây thần kinh (nhanh khi HA tăng, chậm khi HA giảm)
      const pulseCount = currentPhase === 0 ? 6 : 2;
      for (let k = 0; k < pulseCount; k++) {
        const prog = ((t * (currentPhase === 0 ? 1.8 : 0.7) + k / pulseCount) % 1);
        items.push({
          x: -35 * (1 - prog), y: -vesselR * (1 - prog) - 115 * prog, z: 0,
          r: 7, c1: '#fef08a', c2: '#eab308', glow: true
        });
      }
      // Hồng cầu chảy trong lòng mạch
      for (let i = 0; i < 24; i++) {
        const bx = ((i * 23 + t * (currentPhase === 0 ? 130 : 65)) % 260) - 130;
        items.push({ x: bx, y: Math.sin(i * 2) * (vesselR * 0.45), z: Math.cos(i * 3) * (vesselR * 0.45), r: 8, c1: '#fca5a5', c2: '#dc2626' });
      }
    }
    // 2. MÔ HÌNH HỆ RAAS ĐIỀU HÒA HUYẾT ÁP
    else if (currentCode === 'TIM_MACH' && currentSub === 1) {
      items.push({ x: -110, y: 20, z: 0, r: 24, c1: '#fda4af', c2: '#be123c', label: 'Thận (Renin)', glow: true });
      items.push({ x: 0, y: -65, z: 0, r: 24, c1: '#93c5fd', c2: '#1d4ed8', label: 'Phổi (Men chuyển ACE)', glow: true });
      items.push({ x: 110, y: 20, z: 0, r: 24, c1: '#fde047', c2: '#b45309', label: currentPhase === 0 ? 'Angiotensin II' : 'Thụ thể AT1 & Aldosterone', glow: true });
      drawTube([{ x: -110, y: 20, z: 0 }, { x: 0, y: -65, z: 0 }, { x: 110, y: 20, z: 0 }], '#38bdf8', 3, w, h);

      for (let i = 0; i < 16; i++) {
        const p = ((t * 0.8 + i / 16) % 1);
        const seg = p < 0.5 ? p * 2 : (p - 0.5) * 2;
        const x = p < 0.5 ? -110 * (1 - seg) : 110 * seg;
        const y = p < 0.5 ? 20 * (1 - seg) - 65 * seg : -65 * (1 - seg) + 20 * seg;
        items.push({ x, y, z: Math.sin(i + t * 3) * 14, r: 7.5, c1: p < 0.5 ? '#fef08a' : '#f87171', c2: p < 0.5 ? '#ca8a04' : '#991b1b', glow: true });
      }
    }
    // 3. MÔ HÌNH THỤ CẢM THỂ ADRENERGIC & CHOLINERGIC (α1, β1, β2, M2)
    else if (currentCode === 'THAN_KINH' && currentSub === 0) {
      const receptors = [
        { x: -105, y: 0, z: 0, label: 'Thụ thể α1 (Co mạch)', c1: '#f87171', c2: '#991b1b', active: currentPhase === 0 },
        { x: -35, y: 0, z: 0, label: 'Thụ thể β1 (Tăng nhịp tim)', c1: '#fbbf24', c2: '#b45309', active: currentPhase === 0 },
        { x: 35, y: 0, z: 0, label: 'Thụ thể β2 (Giãn PQ)', c1: '#34d399', c2: '#047857', active: currentPhase === 1 },
        { x: 105, y: 0, z: 0, label: 'Thụ thể M2 (Chậm tim)', c1: '#60a5fa', c2: '#1d4ed8', active: currentPhase === 1 }
      ];
      drawTube([{ x: -140, y: 0, z: 0 }, { x: 140, y: 0, z: 0 }], 'rgba(148,163,184,0.45)', 6, w, h);
      receptors.forEach(rc => {
        const pulseR = rc.active ? 20 + 4 * Math.sin(t * 6) : 15;
        items.push({ x: rc.x, y: rc.y, z: rc.z, r: pulseR, c1: rc.c1, c2: rc.c2, label: rc.label, glow: rc.active });
        if (rc.active) {
          for (let k = 0; k < 5; k++) {
            const ly = -85 + ((t * 70 + k * 18) % 80);
            items.push({ x: rc.x + Math.sin(k + t * 4) * 8, y: ly, z: 0, r: 6, c1: '#fef08a', c2: '#eab308', glow: true });
          }
        }
      });
    // 2. MÔ HÌNH HỆ RAAS ĐIỀU HÒA HUYẾT ÁP
    else if (currentCode === 'TIM_MACH' && currentSub === 1) {
      items.push({ x: -110, y: 20, z: 0, r: 24, c1: '#fda4af', c2: '#be123c', label: 'Thận (Renin)', glow: true });
      items.push({ x: 0, y: -65, z: 0, r: 24, c1: '#93c5fd', c2: '#1d4ed8', label: 'Phổi (Men chuyển ACE)', glow: true });
      items.push({ x: 110, y: 20, z: 0, r: 24, c1: '#fde047', c2: '#b45309', label: currentPhase === 0 ? 'Angiotensin II' : 'Thụ thể AT1 & Aldosterone', glow: true });
      drawTube([{ x: -110, y: 20, z: 0 }, { x: 0, y: -65, z: 0 }, { x: 110, y: 20, z: 0 }], '#38bdf8', 3, w, h);

      for (let i = 0; i < 16; i++) {
        const p = ((t * 0.8 + i / 16) % 1);
        const seg = p < 0.5 ? p * 2 : (p - 0.5) * 2;
        const x = p < 0.5 ? -110 * (1 - seg) : 110 * seg;
        const y = p < 0.5 ? 20 * (1 - seg) - 65 * seg : -65 * (1 - seg) + 20 * seg;
        items.push({ x, y, z: Math.sin(i + t * 3) * 14, r: 7.5, c1: p < 0.5 ? '#fef08a' : '#f87171', c2: p < 0.5 ? '#ca8a04' : '#991b1b', glow: true });
      }
    }
    // 3. MÔ HÌNH THỤ CẢM THỂ ADRENERGIC & CHOLINERGIC (α1, β1, β2, M2)
    else if (currentCode === 'THAN_KINH' && currentSub === 0) {
      const receptors = [
        { x: -105, y: 0, z: 0, label: 'Thụ thể α1 (Co mạch)', c1: '#f87171', c2: '#991b1b', active: currentPhase === 0 },
        { x: -35, y: 0, z: 0, label: 'Thụ thể β1 (Tăng nhịp tim)', c1: '#fbbf24', c2: '#b45309', active: currentPhase === 0 },
        { x: 35, y: 0, z: 0, label: 'Thụ thể β2 (Giãn PQ)', c1: '#34d399', c2: '#047857', active: currentPhase === 1 },
        { x: 105, y: 0, z: 0, label: 'Thụ thể M2 (Chậm tim)', c1: '#60a5fa', c2: '#1d4ed8', active: currentPhase === 1 }
      ];
      drawTube([{ x: -140, y: 0, z: 0 }, { x: 140, y: 0, z: 0 }], 'rgba(148,163,184,0.45)', 6, w, h);
      receptors.forEach(rc => {
        const pulseR = rc.active ? 20 + 4 * Math.sin(t * 6) : 15;
        items.push({ x: rc.x, y: rc.y, z: rc.z, r: pulseR, c1: rc.c1, c2: rc.c2, label: rc.label, glow: rc.active });
        if (rc.active) {
          for (let k = 0; k < 5; k++) {
            const ly = -85 + ((t * 70 + k * 18) % 80);
            items.push({ x: rc.x + Math.sin(k + t * 4) * 8, y: ly, z: 0, r: 6, c1: '#fef08a', c2: '#eab308', glow: true });
          }
        }
      });
    }
    // 4. MÔ HÌNH ĐỘNG CAO CẤP CHO CÁC CHUYÊN ĐỀ CÒN LẠI
    else {
      const themes = {
        MAU: { a1: '#ff6b6b', a2: '#991b1b', b1: '#fef08a', b2: '#38bdf8' },
        TIM_MACH: { a1: '#fb7185', a2: '#9f1239', b1: '#fde047', b2: '#38bdf8' },
        HO_HAP: { a1: '#f87171', a2: '#b91c1c', b1: '#38bdf8', b2: '#fef08a' },
        TIEU_HOA: { a1: '#fbbf24', a2: '#b45309', b1: '#34d399', b2: '#38bdf8' },
        TIET_NIEU: { a1: '#22d3ee', a2: '#0e7490', b1: '#fde047', b2: '#a855f7' },
        NOI_TIET: { a1: '#c084fc', a2: '#6b21a8', b1: '#fde047', b2: '#34d399' },
        SINH_DUC: { a1: '#f472b6', a2: '#9d174d', b1: '#fde047', b2: '#38bdf8' },
        THAN_KINH: { a1: '#facc15', a2: '#a16207', b1: '#38bdf8', b2: '#10b981' }
      }[currentCode] || { a1: '#38bdf8', a2: '#0369a1', b1: '#fde047', b2: '#10b981' };

      const modeFlip = currentSub * 2 + currentPhase;
      for (let i = 0; i < 54; i++) {
        const ang = (i / 54) * Math.PI * 4 + t * 0.65;
        const wave = Math.sin(ang * 2 + t * (currentPhase === 0 ? 3.2 : -3.2)) * 30;
        const rad = (modeFlip % 2 === 0 ? 72 : 55) + wave;
        const isLigand = i % 3 === 0;
        items.push({
          x: Math.cos(ang) * rad,
          y: (i - 27) * 3.4,
          z: Math.sin(ang) * rad,
          r: isLigand ? 11.5 : 7.5,
          c1: isLigand ? themes.b1 : themes.a1,
          c2: isLigand ? themes.b2 : themes.a2,
          glow: isLigand && i % 6 === 0
        });
      }
      items.push({ x: 0, y: 0, z: 0, r: 22 + 3 * Math.sin(t * 4), c1: themes.b1, c2: themes.a2, glow: true });
    }

    const projected = items.map(it => ({ ...it, p: project(it.x, it.y, it.z, w, h) }));
    projected.sort((a, b) => b.p.z - a.p.z);
    projected.forEach(it => drawNode(it.p, it.r, it.c1, it.c2, it.label, it.glow));
  }

  function loop(ms) {
    animId = requestAnimationFrame(loop);
    if (!isPaused) {
      if (!isDrag) rotY += 0.007;
      renderFrame(ms * 0.001);
    }
  }

  function selectModel(subIdx) {
    currentSub = subIdx;
    currentPhase = 0;
    const list = Object.getOwnPropertyDescriptor(LIBRARY, currentCode)?.value || LIBRARY.TIM_MACH;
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
