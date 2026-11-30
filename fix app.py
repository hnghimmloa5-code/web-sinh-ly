import os, re

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")
app_path = os.path.join(WEB_DIR, "app.js")
txt = open(app_path, "r", encoding="utf-8").read()

# Thay thế phần cuối hàm submit() để chấm điểm + hiện bảng kết quả + tạo 2 nút lựa chọn
start_sub = txt.find("function submit() {")
end_sub = txt.find("document.querySelectorAll('.hotspot')")

NEW_SUBMIT = """function submit() {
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
  const resChap = document.getElementById('res-chap');
  const resScore = document.getElementById('res-score');
  const resOk = document.getElementById('res-ok');
  const resErr = document.getElementById('res-err');
  const resTime = document.getElementById('res-time');

  if (resChap) resChap.textContent = sessionType === 'chapter' && c ? `${c.tag}: ${c.title}` : (document.getElementById('q-chap')?.textContent || 'Tổng hợp');
  if (resScore) resScore.textContent = ((ok / tot) * 10).toFixed(1);
  if (resOk) resOk.textContent = `${ok}/${tot}`;
  if (resErr) resErr.textContent = `${tot - ok}`;
  if (resTime) resTime.textContent = `${String(Math.floor(sec / 60)).padStart(2, '0')}:${String(sec % 60).padStart(2, '0')}`;
  updateWrongBadges();

  // Mở màn hình kết quả chấm điểm
  if (typeof showView === 'function') {
    showView('result');
  } else {
    document.querySelectorAll('.view, section[id^="view-"]').forEach(v => v.classList.add('hidden'));
    const resEl = document.getElementById('view-result') || document.getElementById('result-view') || resScore?.closest('section, div[id]');
    if (resEl) resEl.classList.remove('hidden');
  }

  // Hiển thị 2 lựa chọn: Ôn tiếp những phần khác hoặc Trở về trang chủ
  const resContainer = resScore?.closest('section, div[id]') || document.body;
  let nextActions = document.getElementById('res-custom-actions');
  if (!nextActions) {
    nextActions = document.createElement('div');
    nextActions.id = 'res-custom-actions';
    nextActions.style.cssText = 'display:flex;gap:12px;flex-wrap:wrap;justify-content:center;margin-top:18px;padding-top:14px;border-top:1px solid rgba(255,255,255,0.1)';
    resContainer.appendChild(nextActions);
  }

  const curIdx = CHAPTERS.findIndex(x => x.code === activeCode);
  const nextChap = CHAPTERS[(curIdx + 1) % CHAPTERS.length];

  nextActions.innerHTML = `
    <button id="btn-next-part" class="btn-primary" style="padding:12px 20px;font-weight:700;cursor:pointer">
      📚 Ôn tiếp phần khác (${nextChap ? nextChap.title : 'Chương tiếp'})
    </button>
    <button id="btn-go-home" class="btn-ghost" style="padding:12px 20px;font-weight:700;cursor:pointer">
      🏠 Trở về Trang chủ
    </button>
  `;

  document.getElementById('btn-next-part').onclick = () => {
    if (nextChap && typeof pick === 'function') {
      pick(nextChap.code);
      if (typeof showView === 'function') showView('home');
      else {
        document.querySelectorAll('.view, section[id^="view-"]').forEach(v => v.classList.add('hidden'));
        const homeEl = document.getElementById('view-home') || document.getElementById('home-view');
        if (homeEl) homeEl.classList.remove('hidden');
      }
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }
  };

  document.getElementById('btn-go-home').onclick = () => {
    if (typeof showView === 'function') {
      showView('home');
    } else {
      document.querySelectorAll('.view, section[id^="view-"]').forEach(v => v.classList.add('hidden'));
      const homeEl = document.getElementById('view-home') || document.getElementById('home-view');
      if (homeEl) homeEl.classList.remove('hidden');
    }
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };
}

"""

if start_sub != -1 and end_sub != -1:
    txt = txt[:start_sub] + NEW_SUBMIT + txt[end_sub:]
    open(app_path, "w", encoding="utf-8").write(txt)

    html_path = os.path.join(WEB_DIR, "index.html")
    html = open(html_path, "r", encoding="utf-8").read()
    html = re.sub(r'src="app\.js(\?v=\d+)?"', 'src="app.js?v=2"', html)
    open(html_path, "w", encoding="utf-8").write(html)
    print("✅ Đã cập nhật nút 'Hoàn thành ✓': Chấm điểm ngay + 2 lựa chọn (Ôn tiếp phần khác / Trở về Trang chủ)!")
else:
    print("⚠️ Không tìm thấy vị trí submit() trong app.js!")
