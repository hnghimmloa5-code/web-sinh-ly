import os

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")

INDEX_HTML = """<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>PhysioLab</title>
  <link rel="stylesheet" href="style.css">
  <script>
    window.MathJax = {
      tex: { inlineMath: [['$', '$'], ['\\\\(', '\\\\)']] }
    };
  </script>
  <script async src="https://jsdelivr.net"></script>
  <style>
    .custom-tools {
      margin-top: 12px;
      padding-top: 12px;
      border-top: 1px solid var(--bd);
      display: flex;
      flex-direction: column;
      gap: 8px;
    }
    .btn-mix {
      background: linear-gradient(135deg, #0ea5e9, #6366f1);
      color: #fff;
    }
    .btn-mix:hover { filter: brightness(1.1); }
    .btn-wrong {
      background: rgba(239, 68, 68, 0.14);
      color: #fca5a5;
      border: 1px solid rgba(239, 68, 68, 0.45);
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 11px 14px;
    }
    .btn-wrong:hover { background: rgba(239, 68, 68, 0.24); }
    .wrong-badge {
      background: var(--er);
      color: #fff;
      padding: 2px 9px;
      border-radius: 99px;
      font-size: 12px;
      font-weight: 800;
    }
    .wrong-badge.zero {
      background: rgba(148, 163, 184, 0.25);
      color: var(--mt);
    }
    .modal-backdrop {
      position: fixed;
      inset: 0;
      background: rgba(2, 6, 23, 0.82);
      backdrop-filter: blur(4px);
      display: flex;
      align-items: center;
      justify-content: center;
      z-index: 999;
      padding: 16px;
    }
    .modal-card {
      background: var(--sf);
      border: 1px solid var(--ac);
      border-radius: 18px;
      padding: 22px;
      width: 100%;
      max-width: 480px;
      max-height: 90vh;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
      gap: 14px;
    }
    .modal-head {
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-bottom: 1px solid var(--bd);
      padding-bottom: 10px;
    }
    .chk-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
    }
    .chk-item {
      display: flex;
      align-items: center;
      gap: 8px;
      background: rgba(255, 255, 255, 0.04);
      padding: 8px 10px;
      border-radius: 8px;
      font-size: 13px;
      cursor: pointer;
      border: 1px solid transparent;
    }
    .chk-item:has(input:checked) {
      border-color: var(--ac);
      background: rgba(56, 189, 248, 0.12);
    }
    .inp-row {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 12px;
    }
    .inp-group {
      display: flex;
      flex-direction: column;
      gap: 6px;
      font-size: 12.5px;
      color: var(--mt);
    }
    .inp-group input, .inp-group select {
      background: #0b1220;
      border: 1px solid var(--bd);
      color: var(--tx);
      padding: 10px 12px;
      border-radius: 9px;
      font-size: 14px;
      font-weight: 700;
    }
    @media (max-width: 520px) {
      .chk-grid, .inp-row { grid-template-columns: 1fr; }
    }
  </style>
</head>
<body>
  <div id="app">
    <section id="screen-explore" class="screen active">
      <header class="topbar">
        <div class="brand"><span class="dot"></span><strong>PHYSIOLAB</strong> <span class="muted">/ ANATOMY LAB</span></div>
        <div id="hdr-chap" class="pill-accent">CHƯƠNG 01</div>
      </header>
      <main class="explore-grid">
        <aside class="panel">
          <div class="p-head"><span>CHUYÊN ĐỀ</span><span class="pill">08</span></div>
          <div id="chap-list" class="chap-list"></div>
          <div class="custom-tools">
            <button id="btn-open-mix" class="btn btn-mix">🔀 Ôn xáo trộn tự chọn</button>
            <button id="btn-wrong-bank" class="btn btn-wrong">
              <span>🔁 Làm lại câu sai</span>
              <span id="wrong-count-badge" class="wrong-badge zero">0</span>
            </button>
          </div>
        </aside>
        <section class="panel panel-center">
          <div class="watermark" id="watermark">BLOOD SYSTEM</div>
          <div class="anatomy-wrap">
            <svg class="torso-svg" viewBox="50 45 540 450" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Minh họa giải phẫu thân trên và hệ tim mạch">
              <defs>
                <linearGradient id="bodyGradient" x1="0" x2="1" y1="0" y2="1">
                  <stop offset="0" stop-color="#c5a59b"/>
                  <stop offset=".45" stop-color="#927873"/>
                  <stop offset="1" stop-color="#48434a"/>
                </linearGradient>
                <linearGradient id="boneGradient" x1="0" x2="0" y1="0" y2="1">
                  <stop offset="0" stop-color="#e4e6d9"/>
                  <stop offset="1" stop-color="#829398"/>
                </linearGradient>
                <radialGradient id="heartGradient">
                  <stop offset="0" stop-color="#ff857b"/>
                  <stop offset=".65" stop-color="#e94d59"/>
                  <stop offset="1" stop-color="#8f263b"/>
                </radialGradient>
                <filter id="softGlow" x="-80%" y="-80%" width="260%" height="260%">
                  <feGaussianBlur stdDeviation="9" result="blur"/>
                  <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
                </filter>
                <pattern id="stageGrid" width="32" height="32" patternUnits="userSpaceOnUse">
                  <path d="M32 0H0V32" fill="none" stroke="#8bb1b6" stroke-opacity=".055" stroke-width="1"/>
                </pattern>
              </defs>
              <rect width="640" height="610" fill="url(#stageGrid)"/>
              <ellipse cx="320" cy="300" rx="204" ry="260" fill="#184149" opacity=".14"/>
              <path d="M273 36c-4 34-12 48-31 60-27 4-52 14-76 30-28 18-51 26-75 34-20 7-30 20-30 39 0 16 13 27 32 30l31 5c-17 42-26 83-27 126-1 67 18 131 30 180 9 36 24 56 48 67 30 14 74 20 145 20s115-6 145-20c24-11 39-31 48-67 12-49 31-113 30-180-1-43-10-84-27-126l31-5c19-3 32-14 32-30 0-19-10-32-30-39-24-8-47-16-75-34-24-16-49-26-76-30-19-12-27-26-31-60z" fill="url(#bodyGradient)" opacity=".82"/>
              <path d="M256 68c-16 17-28 34-32 58-5 24-3 46 7 67l24-11 17-94zm128 0c16 17 28 34 32 58 5 24 3 46-7 67l-24-11-17-94z" fill="#d2a092" opacity=".38"/>
              <g fill="#ecc0b2" opacity=".17">
                <path d="M204 137c28-16 69-11 105 10-10 24-27 43-52 48-27 5-54-12-68-35 1-9 6-17 15-23z"/>
                <path d="M436 137c-28-16-69-11-105 10 10 24 27 43 52 48 27 5 54-12 68-35-1-9-6-17-15-23z"/>
              </g>
              <path d="M218 114c33 13 67 18 102 18s69-5 102-18" fill="none" stroke="url(#boneGradient)" stroke-width="9" stroke-linecap="round" opacity=".92"/>
              <path d="M311 125v242" fill="none" stroke="url(#boneGradient)" stroke-width="12" stroke-linecap="round" opacity=".8"/>
              <path d="M329 125v242" fill="none" stroke="#596b70" stroke-width="3" stroke-linecap="round" opacity=".72"/>
              <g fill="#b95e67" opacity=".38">
                <path d="M296 171c-27-15-56-6-72 23-19 35-26 81-14 112 9 23 32 28 51 9 20-20 27-48 32-76z"/>
                <path d="M344 171c27-15 56-6 72 23 19 35 26 81 14 112-9 23-32 28-51 9-20-20-27-48-32-76z"/>
              </g>
              <g fill="none" stroke="url(#boneGradient)" stroke-linecap="round" opacity=".82">
                <path d="M307 159c-38-31-90-34-129-13-24 13-38 34-35 55 4 25 36 39 87 40 27 1 50-7 75-23" stroke-width="8"/>
                <path d="M333 159c38-31 90-34 129-13 24 13 38 34 35 55-4 25-36 39-87 40-27 1-50-7-75-23" stroke-width="8"/>
                <path d="M307 194c-37-22-81-23-117-8-24 10-39 27-37 45 3 22 32 35 77 37 29 1 52-7 77-20" stroke-width="7"/>
                <path d="M333 194c37-22 81-23 117-8 24 10 39 27 37 45-3 22-32 35-77 37-29 1-52-7-77-20" stroke-width="7"/>
                <path d="M307 231c-34-18-73-18-106-5-23 9-37 24-35 41 2 20 29 32 70 34 29 1 50-5 71-17" stroke-width="6"/>
                <path d="M333 231c34-18 73-18 106-5 23 9 37 24 35 41-2 20-29 32-70 34-29 1-50-5-71-17" stroke-width="6"/>
                <path d="M307 266c-30-14-63-13-92-2-20 8-33 21-31 36 2 17 25 28 60 29 25 1 46-4 63-14" stroke-width="6"/>
                <path d="M333 266c30-14 63-13 92-2 20 8 33 21 31 36-2 17-25 28-60 29-25 1-46-4-63-14" stroke-width="6"/>
                <path d="M307 297c-24-10-50-9-73-1-17 6-27 17-25 29 1 14 20 23 48 24 21 1 37-3 50-11" stroke-width="5"/>
                <path d="M333 297c24-10 50-9 73-1 17 6 27 17 25 29-1 14-20 23-48 24-21 1-37-3-50-11" stroke-width="5"/>
              </g>
              <g fill="#cfaa9c" opacity=".62">
                <path d="M181 122c-33 11-68 30-88 54-10 12-8 25 2 31 11 7 24 1 38-9l66-50z"/>
                <path d="M459 122c33 11 68 30 88 54 10 12 8 25-2 31-11 7-24 1-38-9l-66-50z"/>
              </g>
              <g fill="#b8c2bd" opacity=".82">
                <circle cx="320" cy="141" r="5"/><circle cx="320" cy="169" r="5"/>
                <circle cx="320" cy="197" r="5"/><circle cx="320" cy="225" r="5"/>
                <circle cx="320" cy="253" r="5"/><circle cx="320" cy="281" r="5"/>
                <circle cx="320" cy="309" r="5"/><circle cx="320" cy="337" r="5"/>
              </g>
              <g fill="none" stroke="#e7b6aa" stroke-opacity=".24" stroke-width="3" stroke-linecap="round">
                <path d="M253 376c20 11 42 17 67 18s47-7 67-18M263 407c17 9 36 14 57 15s40-6 57-15M270 439c15 8 31 12 50 13s35-5 50-13M280 470c12 6 26 9 40 9s28-3 40-9"/>
                <path d="M286 379v23m-11 7v24m7 7v30m76-91v23m11 7v24m-7 7v30"/>
              </g>
                <path d="M333 231c34-18 73-18 106-5 23 9 37 24 35 41-2 20-29 32-70 34-29 1-50-5-71-17" stroke-width="6"/>
                <path d="M307 266c-30-14-63-13-92-2-20 8-33 21-31 36 2 17 25 28 60 29 25 1 46-4 63-14" stroke-width="6"/>
                <path d="M333 266c30-14 63-13 92-2 20 8 33 21 31 36-2 17-25 28-60 29-25 1-46-4-63-14" stroke-width="6"/>
                <path d="M307 297c-24-10-50-9-73-1-17 6-27 17-25 29 1 14 20 23 48 24 21 1 37-3 50-11" stroke-width="5"/>
                <path d="M333 297c24-10 50-9 73-1 17 6 27 17 25 29-1 14-20 23-48 24-21 1-37-3-50-11" stroke-width="5"/>
              </g>
              <g fill="#cfaa9c" opacity=".62">
                <path d="M181 122c-33 11-68 30-88 54-10 12-8 25 2 31 11 7 24 1 38-9l66-50z"/>
                <path d="M459 122c33 11 68 30 88 54 10 12 8 25-2 31-11 7-24 1-38-9l-66-50z"/>
              </g>
              <g fill="#b8c2bd" opacity=".82">
                <circle cx="320" cy="141" r="5"/><circle cx="320" cy="169" r="5"/>
                <circle cx="320" cy="197" r="5"/><circle cx="320" cy="225" r="5"/>
                <circle cx="320" cy="253" r="5"/><circle cx="320" cy="281" r="5"/>
                <circle cx="320" cy="309" r="5"/><circle cx="320" cy="337" r="5"/>
              </g>
              <g fill="none" stroke="#e7b6aa" stroke-opacity=".24" stroke-width="3" stroke-linecap="round">
                <path d="M253 376c20 11 42 17 67 18s47-7 67-18M263 407c17 9 36 14 57 15s40-6 57-15M270 439c15 8 31 12 50 13s35-5 50-13M280 470c12 6 26 9 40 9s28-3 40-9"/>
                <path d="M286 379v23m-11 7v24m7 7v30m76-91v23m11 7v24m-7 7v30"/>
              </g>
              <path d="M340 197c-14-15-39-9-42 11-4 23 25 48 50 61 19-17 38-43 30-61-8-17-29-20-38-11z" fill="url(#heartGradient)" stroke="#ffaaa0" stroke-width="2" filter="url(#softGlow)"/>
              <path d="M340 198c-1-20 7-34 22-44m-18 46c-15-18-17-34-12-48m9 52c10-4 23-2 31 6" fill="none" stroke="#ef9a91" stroke-width="7" stroke-linecap="round"/>
            </svg>
            <button class="hotspot" data-ch="THAN_KINH" style="top:12%;left:50%">Thần kinh</button>
            <button class="hotspot" data-ch="NOI_TIET" style="top:22%;left:68%">Nội tiết</button>
            <button class="hotspot" data-ch="HO_HAP" style="top:34%;left:32%">Hô hấp</button>
            <button class="hotspot" data-ch="TIM_MACH" style="top:42%;left:62%">Tim mạch</button>
            <button class="hotspot active" data-ch="MAU" style="top:54%;left:26%">Hệ Máu</button>
            <button class="hotspot" data-ch="TIEU_HOA" style="top:64%;left:52%">Tiêu hóa</button>
            <button class="hotspot" data-ch="TIET_NIEU" style="top:74%;left:34%">Tiết niệu</button>
            <button class="hotspot" data-ch="SINH_DUC" style="top:86%;left:50%">Sinh dục</button>
          </div>
        </section>
        <aside class="panel">
          <div class="sum-wrap">
            <div>
              <div id="sum-tag" class="tag">CHƯƠNG I</div>
              <h1 id="sum-title">Sinh lý Hệ Máu</h1>
              <p id="sum-desc"></p>
              <div class="stats-box">
                <div class="s-row"><span>Ngân hàng</span><strong id="sum-cnt">0 câu hỏi</strong></div>
                <div class="s-row"><span>Giải thích</span><strong>Cơ chế Guyton A–E</strong></div>
                <div class="s-row"><span>Thi thử nhanh</span><strong>20 câu / 15 phút</strong></div>
              </div>
            </div>
            <div class="btns">
              <button id="btn-study" class="btn btn-pri">Bắt đầu Học</button>
              <button id="btn-exam" class="btn btn-sec">Thi thử (20 câu)</button>
            </div>
          </div>
        </aside>
      </main>
    </section>

    <section id="screen-quiz" class="screen">
      <header class="topbar">
        <button id="btn-back" class="btn-ghost">← Quay lại</button>
        <div class="q-hdr">
          <span id="mode-tag" class="m-tag">HỌC</span>
          <strong id="q-chap">Chương I</strong>
        </div>
        <div id="timer" class="timer hidden">15:00</div>
      </header>
      <div class="q-stage">
        <div class="q-card">
          <div class="p-track"><div id="p-fill" class="p-fill"></div></div>
          <div class="q-body">
            <div class="q-meta">
              <span id="q-num" class="q-num">Câu 01 / 20</span>
              <span id="q-src" class="muted">Sinh lý học</span>
            </div>
            <h2 id="q-text" class="q-title"></h2>
            <div id="q-opts" class="opts"></div>
            <div id="q-exp" class="exp hidden">
              <div class="exp-t">Phân tích cơ chế sinh lý:</div>
              <div id="q-exp-b"></div>
            </div>
          </div>
          <div class="q-foot">
            <button id="btn-prev" class="btn btn-sec">← Câu trước</button>
            <button id="btn-next" class="btn btn-pri">Câu tiếp theo →</button>
          </div>
        </div>
      </div>
    </section>

    <section id="screen-result" class="screen">
      <div class="res-box">
        <div id="res-chap" class="tag">KẾT QUẢ</div>
        <h2>Hoàn thành bài luyện tập</h2>
        <div class="ring">
          <strong id="res-score">0.0</strong>
          <span>ĐIỂM</span>
        </div>
        <div class="res-grid">
          <div class="r-item ok"><strong id="res-ok">0</strong><span>Đúng</span></div>
          <div class="r-item err"><strong id="res-err">0</strong><span>Sai</span></div>
          <div class="r-item"><strong id="res-time">00:00</strong><span>Thời gian</span></div>
        </div>
        <div class="btns">
          <button id="btn-retry-wrong-res" class="btn btn-wrong">
            <span>🔁 Làm lại câu sai</span>
            <span id="res-wrong-badge" class="wrong-badge zero">0</span>
          </button>
          <button id="btn-retry" class="btn btn-pri">Làm lại đề này</button>
          <button id="btn-home" class="btn btn-sec">Quay lại màn hình chính</button>
        </div>
      </div>
    </section>
  </div>

  <div id="mix-modal" class="modal-backdrop hidden">
    <div class="modal-card">
      <div class="modal-head">
        <strong>🔀 Cấu hình Ôn xáo trộn tự chọn</strong>
        <button id="btn-close-mix" class="btn-ghost" style="padding:4px 10px">✕</button>
      </div>
      <div>
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;font-size:13px">
          <span class="muted">Chọn các chuyên đề muốn trộn:</span>
          <button type="button" id="btn-toggle-all" class="btn-ghost" style="padding:3px 9px;font-size:12px">Chọn / Bỏ tất cả</button>
        </div>
        <div id="mix-chap-checks" class="chk-grid"></div>
      </div>
      <div class="inp-row">
        <div class="inp-group">
          <label for="mix-count">Số lượng câu hỏi:</label>
          <input type="number" id="mix-count" min="1" max="500" value="30">
        </div>
        <div class="inp-group">
          <label for="mix-mins">Thời gian (phút, 0 = không giới hạn):</label>
          <input type="number" id="mix-mins" min="0" max="180" value="20">
        </div>
      </div>
      <div class="inp-group">
        <label for="mix-style">Hình thức làm bài:</label>
        <select id="mix-style">
          <option value="study">Học (Hiện đáp án & giải thích ngay từng câu)</option>
          <option value="exam">Thi thử (Tính giờ, nộp bài mới chấm điểm)</option>
        </select>
      </div>
      <button id="btn-start-mix" class="btn btn-mix">Bắt đầu làm bài xáo trộn 🚀</button>
    </div>
  </div>

  <script src="app.js"></script>
</body>
</html>
"""
APP_JS = """const CHAPTERS = [
  { code: 'MAU', file: 'chuong_1_sinh_ly_mau.json', num: '01', tag: 'CHƯƠNG I', en: 'BLOOD SYSTEM', title: 'Sinh lý Hệ Máu', desc: 'Cơ chế đông cầm máu, nhóm máu hệ ABO/Rh, hồng cầu, bạch cầu và miễn dịch.' },
  { code: 'TIM_MACH', file: 'chuong_2_sinh_ly_tim_mach.json', num: '02', tag: 'CHƯƠNG II', en: 'CARDIOVASCULAR', title: 'Sinh lý Tim mạch', desc: 'Chu chuyển tim, điện thế hoạt động cơ tim, điều hòa huyết áp và vi tuần hoàn.' },
  { code: 'HO_HAP', file: 'chuong_3_sinh_ly_ho_hap.json', num: '03', tag: 'CHƯƠNG III', en: 'RESPIRATORY', title: 'Sinh lý Hô hấp', desc: 'Cơ học thông khí phổi, chất hoạt diện Surfactant và trao đổi khí phế nang.' },
  { code: 'TIEU_HOA', file: 'chuong_4_sinh_ly_tieu_hoa.json', num: '04', tag: 'CHƯƠNG IV', en: 'DIGESTIVE', title: 'Sinh lý Tiêu hóa', desc: 'Cơ chế bài tiết dịch vị, dịch tụy, mật, nhu động ruột và hấp thu dinh dưỡng.' },
  { code: 'TIET_NIEU', file: 'chuong_5_sinh_ly_tiet_nieu.json', num: '05', tag: 'CHƯƠNG V', en: 'RENAL SYSTEM', title: 'Sinh lý Tiết niệu', desc: 'Cơ chế lọc cầu thận, tái hấp thu ống thận và điều hòa thăng bằng kiềm toan.' },
  { code: 'NOI_TIET', file: 'chuong_6_sinh_ly_noi_tiet.json', num: '06', tag: 'CHƯƠNG VI', en: 'ENDOCRINE', title: 'Sinh lý Nội tiết', desc: 'Trục hạ đồi - tuyến yên - tuyến đích và cơ chế tác dụng của hormon.' },
  { code: 'SINH_DUC', file: 'chuong_7_sinh_ly_sinh_duc.json', num: '07', tag: 'CHƯƠNG VII', en: 'REPRODUCTIVE', title: 'Sinh lý Sinh dục', desc: 'Điều hòa nội tiết sinh sản nam và nữ, chu kỳ kinh nguyệt và thai kỳ.' },
  { code: 'THAN_KINH', file: 'chuong_8_sinh_ly_than_kinh.json', num: '08', tag: 'CHƯƠNG VIII', en: 'NEUROPHYSIOLOGY', title: 'Sinh lý Thần kinh – Cơ', desc: 'Điện thế nghỉ, dẫn truyền xung thần kinh, synap, co cơ vân và giác quan.' }
];

const WRONG_KEY = 'physiolab_wrong_ids_v1';
let bank = [], activeCode = 'MAU', mode = 'study', sessionType = 'chapter', pool = [], idx = 0, answers = {}, timer = null, timeLeft = 900, tStart = 0;

function getWrongIds() {
  try {
    const raw = JSON.parse(localStorage.getItem(WRONG_KEY) || '[]');
    return Array.isArray(raw) ? raw : [];
  } catch (e) {
    return [];
  }
}

function saveWrongIds(ids) {
  const unique = [...new Set(ids)];
  localStorage.setItem(WRONG_KEY, JSON.stringify(unique));
  updateWrongBadges();
}

function getQuestionUid(q) {
  return q.id || (q.chapter + '::' + (q.question || '').slice(0, 60));
}

function addWrongQuestion(q) {
  const uid = getQuestionUid(q);
  const list = getWrongIds();
  if (!list.includes(uid)) {
    list.push(uid);
    saveWrongIds(list);
  }
}

function removeWrongQuestion(q) {
  const uid = getQuestionUid(q);
  const list = getWrongIds().filter(id => id !== uid);
  saveWrongIds(list);
}

function updateWrongBadges() {
  const validIds = new Set(bank.map(getQuestionUid));
  const currentWrong = getWrongIds().filter(id => validIds.has(id));
  const count = currentWrong.length;

  ['wrong-count-badge', 'res-wrong-badge'].forEach(elId => {
    const el = document.getElementById(elId);
    if (!el) return;
    el.textContent = count;
    el.classList.toggle('zero', count === 0);
  });
}

const go = id => {
  document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
  document.getElementById(id).classList.add('active');
};

async function init() {
  const res = await Promise.all(CHAPTERS.map(c => fetch(c.file + '?v=' + Date.now()).then(r => r.ok ? r.json() : []).catch(() => [])));
  bank = res.flat();
  if (!bank.length) {
    const fb = await fetch('questions.json?v=' + Date.now()).then(r => r.ok ? r.json() : []).catch(() => []);
    bank = fb;
  }

  document.getElementById('chap-list').innerHTML = CHAPTERS.map(c => {
    const cnt = bank.filter(q => q.chapter === c.code).length;
    return `<div class="chap-item" data-code="${c.code}" onclick="pick('${c.code}')"><span>${c.num}. ${c.title.replace('Sinh lý ', '')}</span><small>${cnt}</small></div>`;
  }).join('');

  document.getElementById('mix-chap-checks').innerHTML = CHAPTERS.map(c => {
    const cnt = bank.filter(q => q.chapter === c.code).length;
    return `<label class="chk-item"><input type="checkbox" value="${c.code}" checked><span>${c.num}. ${c.title.replace('Sinh lý ', '')} (${cnt})</span></label>`;
  }).join('');

  updateWrongBadges();
  pick('MAU');
}

function pick(code) {
  activeCode = code;
  const c = CHAPTERS.find(x => x.code === code), cnt = bank.filter(q => q.chapter === code).length;
  document.querySelectorAll('.chap-item').forEach(e => e.classList.toggle('active', e.dataset.code === code));
  document.querySelectorAll('.hotspot').forEach(e => e.classList.toggle('active', e.dataset.ch === code));
  document.getElementById('hdr-chap').textContent = `CHƯƠNG ${c.num} — ${c.title.toUpperCase()}`;
  document.getElementById('watermark').textContent = c.en;
  document.getElementById('sum-tag').textContent = c.tag;
  document.getElementById('sum-title').textContent = c.title;
  document.getElementById('sum-desc').textContent = c.desc;
  document.getElementById('sum-cnt').textContent = `${cnt} câu hỏi`;
}

function launchQuiz({ questions, quizMode, type, title, minutes }) {
  if (!questions.length) return alert('Chưa có câu hỏi phù hợp!');
  pool = questions;
  mode = quizMode;
  sessionType = type;
  idx = 0;
  answers = {};
  tStart = Date.now();

  document.getElementById('q-chap').textContent = title;
  const tag = document.getElementById('mode-tag'), tm = document.getElementById('timer');
  clearInterval(timer);

  if (minutes > 0) {
    tag.textContent = quizMode === 'exam' ? 'THI THỬ' : 'ÔN TẬP TÍNH GIỜ';
    tag.classList.add('exam');
    tm.classList.remove('hidden', 'danger');
    timeLeft = Math.round(minutes * 60);
    clock();
    timer = setInterval(() => {
      timeLeft--;
      clock();
      if (timeLeft <= 30) tm.classList.add('danger');
      if (timeLeft <= 0) { clearInterval(timer); submit(); }
    }, 1000);
  } else {
    tag.textContent = type === 'wrong' ? 'LUYỆN CÂU SAI' : 'BẮT ĐẦU HỌC';
    tag.classList.remove('exam');
    tm.classList.add('hidden');
  }

  go('screen-quiz');
  renderQ();
}

function start(m) {
  const list = bank.filter(q => q.chapter === activeCode);
  const c = CHAPTERS.find(x => x.code === activeCode);
  const selectedPool = m === 'exam' ? [...list].sort(() => Math.random() - 0.5).slice(0, 20) : [...list];
  launchQuiz({
    questions: selectedPool,
    quizMode: m,
    type: 'chapter',
    title: `${c.tag}: ${c.title}`,
    minutes: m === 'exam' ? 15 : 0
  });
}

function startCustomMix() {
  const checked = Array.from(document.querySelectorAll('#mix-chap-checks input:checked')).map(el => el.value);
  if (!checked.length) return alert('Bạn hãy chọn ít nhất 1 chuyên đề!');

  const count = Math.max(1, parseInt(document.getElementById('mix-count').value || '20', 10));
  const mins = Math.max(0, parseInt(document.getElementById('mix-mins').value || '0', 10));
  const style = document.getElementById('mix-style').value;

  const filtered = bank.filter(q => checked.includes(q.chapter));
  if (!filtered.length) return alert('Các chuyên đề đã chọn chưa có câu hỏi!');

  const shuffled = [...filtered].sort(() => Math.random() - 0.5).slice(0, count);
  document.getElementById('mix-modal').classList.add('hidden');

  launchQuiz({
    questions: shuffled,
    quizMode: style,
    type: 'mix',
    title: `Ôn xáo trộn (${checked.length} chuyên đề — ${shuffled.length} câu)`,
    minutes: mins
  });
}

function startWrongPractice() {
  const wrongSet = new Set(getWrongIds());
  const wrongPool = bank.filter(q => wrongSet.has(getQuestionUid(q)));
  if (!wrongPool.length) {
    return alert('Tuyệt vời! Bạn hiện có 0 câu sai cần làm lại.');
  }
  const shuffled = [...wrongPool].sort(() => Math.random() - 0.5);
  launchQuiz({
    questions: shuffled,
    quizMode: 'study',
    type: 'wrong',
    title: `Khắc phục câu sai (Còn ${shuffled.length} câu)`,
    minutes: 0
  });
}

function clock() {
  document.getElementById('timer').textContent = `${String(Math.floor(timeLeft / 60)).padStart(2, '0')}:${String(timeLeft % 60).padStart(2, '0')}`;
}

function renderQ() {
  const q = pool[idx], tot = pool.length, pk = answers[idx], ABC = ['A', 'B', 'C', 'D', 'E'];
  document.getElementById('p-fill').style.width = `${((idx + 1) / tot) * 100}%`;
  document.getElementById('q-num').textContent = `Câu ${String(idx + 1).padStart(2, '0')} / ${String(tot).padStart(2, '0')}`;
  document.getElementById('q-src').textContent = q.source || q.chapterName || 'Sinh lý học';
  document.getElementById('q-text').innerHTML = q.question;
  document.getElementById('q-opts').innerHTML = q.options.map((o, i) => {
    let cls = 'opt-btn';
    if (pk !== undefined) {
      if (mode === 'study') cls += i === q.answer ? ' correct' : (i === pk ? ' wrong' : '');
      else if (i === pk) cls += ' selected';
    }
    return `<button class="${cls}" ${mode === 'study' && pk !== undefined ? 'disabled' : ''} onclick="choose(${i})"><strong>${ABC[i]}.</strong> ${o}</button>`;
  }).join('');
  const exp = document.getElementById('q-exp');
  if (mode === 'study' && pk !== undefined) {
    document.getElementById('q-exp-b').innerHTML = q.explanation || 'Chưa có giải thích.';
    exp.classList.remove('hidden');
  } else exp.classList.add('hidden');
  document.getElementById('btn-prev').style.visibility = idx === 0 ? 'hidden' : 'visible';
  document.getElementById('btn-next').textContent = idx === tot - 1 ? 'Hoàn thành ✓' : 'Câu tiếp theo →';
  if (window.MathJax && MathJax.typesetPromise) MathJax.typesetPromise();
}

function choose(i) {
  answers[idx] = i;
  const q = pool[idx];
  if (mode === 'study') {
    if (i === q.answer) {
      removeWrongQuestion(q);
    } else {
      addWrongQuestion(q);
    }
    if (sessionType === 'wrong') {
      const rem = getWrongIds().length;
      document.getElementById('q-chap').textContent = `Khắc phục câu sai (Còn ${rem} câu)`;
    }
  }
  renderQ();
}

  const q = pool[idx], tot = pool.length, pk = answers[idx], ABC = ['A', 'B', 'C', 'D', 'E'];
  document.getElementById('p-fill').style.width = `${((idx + 1) / tot) * 100}%`;
  document.getElementById('q-num').textContent = `Câu ${String(idx + 1).padStart(2, '0')} / ${String(tot).padStart(2, '0')}`;
  document.getElementById('q-src').textContent = q.source || q.chapterName || 'Sinh lý học';
  document.getElementById('q-text').innerHTML = q.question;
  document.getElementById('q-opts').innerHTML = q.options.map((o, i) => {
    let cls = 'opt-btn';
    if (pk !== undefined) {
      if (mode === 'study') cls += i === q.answer ? ' correct' : (i === pk ? ' wrong' : '');
      else if (i === pk) cls += ' selected';
    }
    return `<button class="${cls}" ${mode === 'study' && pk !== undefined ? 'disabled' : ''} onclick="choose(${i})"><strong>${ABC[i]}.</strong> ${o}</button>`;
  }).join('');
  const exp = document.getElementById('q-exp');
  if (mode === 'study' && pk !== undefined) {
    document.getElementById('q-exp-b').innerHTML = q.explanation || 'Chưa có giải thích.';
    exp.classList.remove('hidden');
  } else exp.classList.add('hidden');
  document.getElementById('btn-prev').style.visibility = idx === 0 ? 'hidden' : 'visible';
  document.getElementById('btn-next').textContent = idx === tot - 1 ? 'Hoàn thành ✓' : 'Câu tiếp theo →';
  if (window.MathJax && MathJax.typesetPromise) MathJax.typesetPromise();
}

function choose(i) {
  answers[idx] = i;
  const q = pool[idx];
  if (mode === 'study') {
    if (i === q.answer) {
      removeWrongQuestion(q);
    } else {
      addWrongQuestion(q);
    }
    if (sessionType === 'wrong') {
      const rem = getWrongIds().length;
      document.getElementById('q-chap').textContent = `Khắc phục câu sai (Còn ${rem} câu)`;
    }
  }
  renderQ();
}

function submit() {
  clearInterval(timer);
  let ok = 0;
  pool.forEach((q, i) => {
    const picked = answers[i];
    if (picked === q.answer) {
      ok++;
      removeWrongQuestion(q);
    } else {
      addWrongQuestion(q);
    }
  });

  const tot = pool.length, sec = Math.floor((Date.now() - tStart) / 1000);
  const c = CHAPTERS.find(x => x.code === activeCode);
  document.getElementById('res-chap').textContent = sessionType === 'chapter' ? `${c.tag}: ${c.title}` : document.getElementById('q-chap').textContent;
  document.getElementById('res-score').textContent = ((ok / tot) * 10).toFixed(1);
  document.getElementById('res-ok').textContent = `${ok}/${tot}`;
  document.getElementById('res-err').textContent = `${tot - ok}`;
  document.getElementById('res-time').textContent = `${String(Math.floor(sec / 60)).padStart(2, '0')}:${String(sec % 60).padStart(2, '0')}`;
  updateWrongBadges();
  go('screen-result');
}

document.querySelectorAll('.hotspot').forEach(b => b.addEventListener('click', () => pick(b.dataset.ch)));
document.getElementById('btn-study').addEventListener('click', () => start('study'));
document.getElementById('btn-exam').addEventListener('click', () => start('exam'));
document.getElementById('btn-back').addEventListener('click', () => { clearInterval(timer); updateWrongBadges(); go('screen-explore'); });
document.getElementById('btn-prev').addEventListener('click', () => { if (idx > 0) { idx--; renderQ(); } });
document.getElementById('btn-next').addEventListener('click', () => { if (idx < pool.length - 1) { idx++; renderQ(); } else submit(); });
document.getElementById('btn-retry').addEventListener('click', () => {
  if (sessionType === 'wrong') startWrongPractice();
  else if (sessionType === 'mix') startCustomMix();
  else start(mode);
});
document.getElementById('btn-home').addEventListener('click', () => { updateWrongBadges(); go('screen-explore'); });

document.getElementById('btn-open-mix').addEventListener('click', () => document.getElementById('mix-modal').classList.remove('hidden'));
document.getElementById('btn-close-mix').addEventListener('click', () => document.getElementById('mix-modal').classList.add('hidden'));
document.getElementById('btn-toggle-all').addEventListener('click', () => {
  const boxes = Array.from(document.querySelectorAll('#mix-chap-checks input'));
  const allChecked = boxes.every(b => b.checked);
  boxes.forEach(b => b.checked = !allChecked);
});
document.getElementById('btn-start-mix').addEventListener('click', startCustomMix);
document.getElementById('btn-wrong-bank').addEventListener('click', startWrongPractice);
document.getElementById('btn-retry-wrong-res').addEventListener('click', startWrongPractice);

init();
"""

with open(os.path.join(WEB_DIR, "index.html"), "w", encoding="utf-8") as f:
    f.write(INDEX_HTML)

with open(os.path.join(WEB_DIR, "app.js"), "w", encoding="utf-8") as f:
    f.write(APP_JS)

print("✅ Đã cập nhật thành công cả 2 file index.html và app.js!")
import os

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")

# 1. Cập nhật index.html: nhúng Three.js, thêm nút Mô phỏng 3D và khung cửa sổ 3D
html_path = os.path.join(WEB_DIR, "index.html")
with open(html_path, "r", encoding="utf-8") as f:
    html = f.read()

three_cdn = '<script src="https://cloudflare.com"></script>\n</head>'
if "three.min.js" not in html:
    html = html.replace("</head>", three_cdn)

btn_3d_html = '<button id="btn-sim-3d" class="btn" style="background:linear-gradient(135deg,#10b981,#0284c7);color:#fff">🧬 Mô phỏng Cơ chế 3D</button>\n              <button id="btn-study"'
if "btn-sim-3d" not in html:
    html = html.replace('<button id="btn-study"', btn_3d_html)

modal_3d_html = """
  <div id="sim3d-modal" class="modal-backdrop hidden" style="z-index:1000">
    <div class="modal-card" style="max-width:860px;width:96%;padding:16px">
      <div class="modal-head">
        <div>
          <span class="tag" id="sim3d-tag">MÔ PHỎNG CƠ CHẾ GUYTON 3D</span>
          <h3 id="sim3d-title" style="margin-top:2px;font-size:17px">Sinh lý Hệ Máu</h3>
        </div>
        <button id="btn-close-3d" class="btn-ghost" style="padding:5px 12px">✕ Đóng</button>
      </div>
      <div style="position:relative;width:100%;height:380px;background:#050a14;border-radius:12px;overflow:hidden;border:1px solid var(--bd)">
        <div id="sim3d-canvas" style="width:100%;height:100%;cursor:grab"></div>
        <div style="position:absolute;bottom:10px;left:12px;right:12px;display:flex;justify-content:space-between;align-items:center;pointer-events:none">
          <span style="font-size:11.5px;color:#94a3b8;background:rgba(8,13,23,.75);padding:4px 10px;border-radius:6px">🖱️ Kéo chuột / Vuốt để xoay 360° • Cuộn để phóng to</span>
          <button id="btn-3d-pause" class="btn-ghost" style="pointer-events:auto;background:rgba(15,23,42,.9);color:#38bdf8;border-color:#38bdf8">⏸ Tạm dừng</button>
        </div>
      </div>
      <div id="sim3d-phases" style="display:flex;gap:8px;flex-wrap:wrap"></div>
      <div id="sim3d-desc" style="background:rgba(56,189,248,.08);border-left:4px solid var(--ac);padding:12px 14px;border-radius:8px;font-size:13.5px;line-height:1.55"></div>
    </div>
  </div>
  <script src="sim3d.js"></script>
  <script src="app.js"></script>
"""
if "sim3d-modal" not in html:
    html = html.replace('<script src="app.js"></script>', modal_3d_html)

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html)

# 2. Gắn sự kiện mở 3D vào app.js
js_path = os.path.join(WEB_DIR, "app.js")
with open(js_path, "r", encoding="utf-8") as f:
    js = f.read()

hook_3d = """
const btn3d = document.getElementById('btn-sim-3d');
if (btn3d) btn3d.addEventListener('click', () => window.openSim3D && window.openSim3D(activeCode));
init();
"""
if "btn-sim-3d" not in js:
    js = js.replace("init();", hook_3d)
    with open(js_path, "w", encoding="utf-8") as f:
        f.write(js)

print("✅ Hoàn tất Bước 1: Đã gắn nút Mô phỏng 3D và khung sân khấu 3D vào web!")
SIM3D_PART1 = """(function () {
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
"""
SIM3D_PART2 = """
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
    const box = document.getElementById('sim3d-canvas');
    renderer.setSize(box.clientWidth, box.clientHeight);
    camera.aspect = box.clientWidth / box.clientHeight;
    camera.updateProjectionMatrix();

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
    const box = document.getElementById('sim3d-canvas');
    renderer.setSize(box.clientWidth, box.clientHeight);
    camera.aspect = box.clientWidth / box.clientHeight;
    camera.updateProjectionMatrix();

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
"""

with open(os.path.join(WEB_DIR, "sim3d.js"), "w", encoding="utf-8") as f:
    f.write(SIM3D_PART1 + SIM3D_PART2)

print("🎉 Đã tạo thành công phòng thí nghiệm 3D (sim3d.js) cho toàn bộ 8 chương!")

