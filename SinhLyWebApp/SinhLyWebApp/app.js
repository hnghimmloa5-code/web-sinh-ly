const CHAPTERS = [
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
  if (typeof showView === 'function') showView('result');
  else {
    document.querySelectorAll('.view, section[id^="view-"]').forEach(v => v.classList.add('hidden'));
    const resEl = document.getElementById('view-result') || document.getElementById('result-view') || document.getElementById('res-score')?.closest('section, div[id]');
    if (resEl) resEl.classList.remove('hidden');
  }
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
  document.querySelectorAll('.hotspot').forEach(b => b.addEventListener('click', () => pick(b.dataset.ch)));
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

document.querySelectorAll('.hotspot').forEach(b => b.addEventListener('click', () => pick(b.dataset.ch)));
  document.getElementById('hdr-chap').textContent = `CHƯƠNG ${c.num} — ${c.title.toUpperCase()}`;
  document.getElementById('watermark').textContent = c.en;
  document.getElementById('sum-tag').textContent = c.tag;
  document.getElementById('sum-title').textContent = c.title;
  document.getElementById('sum-desc').textContent = c.desc;
  document.getElementById('sum-cnt').textContent = `${cnt} câu hỏi`;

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


const btn3d = document.getElementById('btn-sim-3d');
if (btn3d) btn3d.addEventListener('click', () => window.openSim3D && window.openSim3D(activeCode));
init();

