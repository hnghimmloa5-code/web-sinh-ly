import os
import re
import shutil

WEB_DIR = r"E:\Web sinh lý\SinhLyWebApp\SinhLyWebApp"
BACKUP_DIR = os.path.join(WEB_DIR, "backup_old")
os.makedirs(BACKUP_DIR, exist_ok=True)

old_svg = ""
for fn in ["index.html", "style.css", "app.js"]:
    p = os.path.join(WEB_DIR, fn)
    if os.path.exists(p):
        shutil.copy2(p, os.path.join(BACKUP_DIR, fn))
        if fn == "index.html":
            with open(p, encoding="utf-8") as f_in:
                m = re.search(r"<svg[\s\S]*?</svg>", f_in.read(), re.I)
                if m:
                    old_svg = m.group(0)

if not old_svg:
    old_svg = (
        '<svg viewBox="0 0 360 460" class="anatomy-svg">'
        '<path d="M180,25 C205,25 220,45 220,70 C220,90 208,105 198,112 L255,135 '
        'C275,145 285,165 285,190 L285,310 L255,310 L255,205 L245,205 L245,435 '
        'L115,435 L115,205 L105,205 L105,310 L75,310 L75,190 C75,165 85,145 '
        '105,135 L162,112 C152,105 140,90 140,70 C140,45 155,25 180,25 Z" '
        'fill="rgba(56,189,248,0.08)" stroke="#38bdf8" stroke-width="1.5"/>'
        '</svg>'
    )

# 1. Tạo file index.html
html_content = f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>PhysioLab</title>
  <link rel="stylesheet" href="style.css">
  <script>
    window.MathJax = {{
      tex: {{ inlineMath: [['$', '$'], ['\\\\(', '\\\\)']] }}
    }};
  </script>
  <script async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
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
        </aside>
        <section class="panel panel-center">
          <div class="watermark" id="watermark">BLOOD SYSTEM</div>
          <div class="anatomy-wrap">
            {old_svg}
            <button class="hotspot" data-ch="THAN_KINH" style="top:12%;left:50%">Thần kinh</button>
            <button class="hotspot" data-ch="NOI_TIET" style="top:23%;left:26%">Nội tiết</button>
            <button class="hotspot" data-ch="HO_HAP" style="top:34%;left:31%">Hô hấp</button>
            <button class="hotspot" data-ch="TIM_MACH" style="top:41%;left:66%">Tim mạch / Tuần hoàn</button>
            <button class="hotspot" data-ch="MAU" style="top:49%;left:25%">Hệ Máu</button>
            <button class="hotspot" data-ch="TIEU_HOA" style="top:57%;left:50%">Tiêu hóa</button>
            <button class="hotspot" data-ch="TIET_NIEU" style="top:66%;left:70%">Tiết niệu</button>
            <button class="hotspot" data-ch="SINH_DUC" style="top:78%;left:50%">Sinh dục</button>
          </div>
        </section>
        <aside class="panel">
          <div class="sum-wrap">
            <div>
              <span id="sum-tag" class="tag">CHƯƠNG I</span>
              <h1 id="sum-title">Sinh lý Hệ Máu</h1>
              <p id="sum-desc"></p>
              <div class="stats-box">
                <div class="s-row"><span>Ngân hàng</span><strong id="sum-cnt">0 câu</strong></div>
                <div class="s-row"><span>Giải thích</span><strong>Cơ chế từng ý A-E</strong></div>
                <div class="s-row"><span>Thi thử</span><strong>20 câu / 15 phút</strong></div>
              </div>
            </div>
            <div class="btns">
              <button id="btn-study" class="btn btn-pri">Bắt đầu Học</button>
              <button id="btn-exam" class="btn btn-sec">Thi thử</button>
            </div>
          </div>
        </aside>
      </main>
    </section>

    <section id="screen-quiz" class="screen">
      <header class="topbar">
        <button id="btn-back" class="btn-ghost">← Quay lại mô hình</button>
        <div class="q-hdr"><span id="mode-tag" class="m-tag">HỌC</span><strong id="q-chap">Chương I</strong></div>
        <div id="timer" class="timer hidden">15:00</div>
      </header>
      <div class="q-stage">
        <div class="q-card">
          <div class="p-track"><div id="p-fill" class="p-fill"></div></div>
          <div class="q-body">
            <div class="q-meta"><span id="q-num" class="q-num">Câu 01 / 20</span><span id="q-src" class="muted"></span></div>
            <h2 id="q-text" class="q-title"></h2>
            <div id="q-opts" class="opts"></div>
            <div id="q-exp" class="exp hidden">
              <div class="exp-t">Phân tích cơ chế sinh lý:</div>
              <div id="q-exp-b"></div>
            </div>
          </div>
          <div class="q-foot">
            <button id="btn-prev" class="btn-ghost">← Câu trước</button>
            <button id="btn-next" class="btn btn-pri">Câu tiếp theo →</button>
          </div>
        </div>
      </div>
    </section>

    <section id="screen-result" class="screen">
      <div class="res-box">
        <span class="tag">KẾT QUẢ</span>
        <h2 id="res-chap"></h2>
        <div class="ring"><strong id="res-score">0.0</strong><span>ĐIỂM</span></div>
        <div class="res-grid">
          <div class="r-item ok"><strong id="res-ok">0</strong><span>Đúng</span></div>
          <div class="r-item err"><strong id="res-err">0</strong><span>Sai</span></div>
          <div class="r-item"><strong id="res-time">00:00</strong><span>Thời gian</span></div>
        </div>
        <div class="btns">
          <button id="btn-retry" class="btn btn-pri">Làm lại chuyên đề</button>
          <button id="btn-home" class="btn btn-sec">Quay lại mô hình giải phẫu</button>
        </div>
      </div>
    </section>
  </div>
  <script src="app.js"></script>
</body>
</html>"""

with open(os.path.join(WEB_DIR, "index.html"), "w", encoding="utf-8") as f:
    f.write(html_content)

# 2. Tạo file style.css (Đã chia nhỏ từng dòng để không bị cắt khi copy)
css_content = """*{box-sizing:border-box;margin:0;padding:0;font-family:'Segoe UI',sans-serif}
:root{--bg:#080d17;--sf:#111827;--bd:rgba(56,189,248,.16);--ac:#38bdf8;--tx:#f8fafc;--mt:#94a3b8;--ok:#10b981;--er:#ef4444}
html,body{height:100vh;width:100vw;overflow:hidden;background:var(--bg);color:var(--tx)}
#app{position:relative;width:100%;height:100%}
.screen{position:absolute;inset:0;display:flex;flex-direction:column;padding:16px 24px;opacity:0;transform:translateY(18px);pointer-events:none;transition:all .4s cubic-bezier(.16,1,.3,1)}
.screen.active{opacity:1;transform:translateY(0);pointer-events:auto}
.topbar{height:50px;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid var(--bd);padding-bottom:12px;margin-bottom:16px}
.brand{display:flex;align-items:center;gap:10px;font-size:14px}
.dot{width:9px;height:9px;border-radius:50%;background:var(--ac);box-shadow:0 0 10px var(--ac)}
.muted{color:var(--mt)}
.pill-accent{font-size:12px;font-weight:700;color:var(--ac);background:rgba(56,189,248,.1);padding:5px 12px;border-radius:99px}
.explore-grid{flex:1;display:grid;grid-template-columns:280px 1fr 330px;gap:18px;min-height:0}
.panel{background:var(--sf);border:1px solid var(--bd);border-radius:16px;padding:18px;display:flex;flex-direction:column;min-height:0;overflow:hidden}
.p-head{display:flex;justify-content:space-between;font-size:12px;font-weight:700;color:var(--mt);margin-bottom:12px}
.pill{background:rgba(255,255,255,.08);padding:2px 8px;border-radius:6px;color:var(--tx)}
.chap-list{flex:1;overflow-y:auto;display:flex;flex-direction:column;gap:8px}
.chap-item{padding:11px 14px;border-radius:10px;background:rgba(255,255,255,.02);border:1px solid transparent;cursor:pointer;display:flex;justify-content:space-between;align-items:center;transition:.2s}
.chap-item:hover{background:rgba(56,189,248,.08)}
.chap-item.active{background:rgba(56,189,248,.14);border-color:var(--ac)}
.chap-item span{font-size:13.5px;font-weight:600}
.chap-item small{color:var(--ac);font-weight:700}
.panel-center{position:relative;align-items:center;justify-content:center;background:radial-gradient(circle,#13233a,#0b1220)}
.watermark{position:absolute;right:20px;top:18px;font-size:13px;font-weight:800;letter-spacing:2px;color:rgba(56,189,248,.45);white-space:nowrap}
.anatomy-wrap{position:relative;width:100%;height:100%;max-width:420px;display:flex;align-items:center;justify-content:center}
.anatomy-wrap svg{width:100%;height:100%;max-height:480px}
.hotspot{position:absolute;transform:translate(-50%,-50%);background:rgba(15,23,42,.92);border:1.5px solid var(--ac);color:var(--tx);padding:5px 11px;border-radius:99px;font-size:12px;font-weight:600;cursor:pointer;white-space:nowrap;transition:.25s}
.hotspot:hover,.hotspot.active{background:var(--ac);color:#080d17;transform:translate(-50%,-50%) scale(1.07);box-shadow:0 0 16px rgba(56,189,248,.65)}
.sum-wrap{display:flex;flex-direction:column;justify-content:space-between;height:100%}
.tag{font-size:11px;font-weight:800;color:var(--ac);letter-spacing:1px}
.sum-wrap h1{font-size:23px;margin:6px 0 10px}
.sum-wrap p{font-size:13.5px;color:var(--mt);line-height:1.55}
.stats-box{background:rgba(0,0,0,.28);border-radius:12px;padding:14px;margin-top:18px;display:flex;flex-direction:column;gap:10px}
.s-row{display:flex;justify-content:space-between;font-size:13px}
.s-row span{color:var(--mt)}
.btns{display:flex;flex-direction:column;gap:10px}
.btn{border:none;border-radius:11px;padding:13px;font-size:14px;font-weight:700;cursor:pointer;transition:.2s}
.btn-pri{background:var(--ac);color:#080d17}
.btn-pri:hover{background:#7dd3fc}
.btn-sec{background:rgba(255,255,255,.06);color:var(--tx);border:1px solid var(--bd)}
.btn-ghost{background:transparent;border:1px solid var(--bd);color:var(--mt);padding:7px 14px;border-radius:9px;cursor:pointer;font-weight:600;font-size:13px}
.q-hdr{display:flex;align-items:center;gap:10px}
.m-tag{font-size:11px;font-weight:800;padding:4px 10px;border-radius:6px;background:rgba(16,185,129,.15);color:var(--ok)}
.m-tag.exam{background:rgba(245,158,11,.15);color:#fbbf24}
.timer{font-size:17px;font-weight:800;padding:5px 14px;border-radius:9px;background:rgba(255,255,255,.06);border:1px solid var(--bd)}
.timer.danger{color:var(--er);border-color:var(--er)}
.hidden{display:none!important}
.q-stage{flex:1;display:flex;align-items:center;justify-content:center;min-height:0}
.q-card{width:100%;max-width:820px;max-height:100%;background:var(--sf);border:1px solid var(--bd);border-radius:18px;display:flex;flex-direction:column;overflow:hidden}
.p-track{width:100%;height:6px;background:rgba(255,255,255,.08)}
.p-fill{height:100%;width:0%;background:var(--ac);transition:width .35s ease}
.q-body{padding:24px 28px;overflow-y:auto;flex:1}
.q-meta{display:flex;justify-content:space-between;font-size:13px;margin-bottom:12px}
.q-num{color:var(--ac);font-weight:700}
.q-title{font-size:17.5px;line-height:1.55;margin-bottom:18px}
.opts{display:flex;flex-direction:column;gap:10px}
.opt-btn{text-align:left;padding:13px 16px;border-radius:11px;background:rgba(255,255,255,.03);border:1.5px solid var(--bd);color:var(--tx);font-size:14.5px;cursor:pointer;transition:.2s;line-height:1.45}
.opt-btn:hover:not(:disabled){border-color:var(--ac);background:rgba(56,189,248,.08)}
.opt-btn.selected{border-color:var(--ac);background:rgba(56,189,248,.18)}
.opt-btn.correct{border-color:var(--ok);background:rgba(16,185,129,.2);color:#a7f3d0}
.opt-btn.wrong{border-color:var(--er);background:rgba(239,68,68,.2);color:#fecaca}
.exp{margin-top:16px;padding:14px 18px;border-radius:10px;background:rgba(56,189,248,.07);border-left:4px solid var(--ac);font-size:14px;line-height:1.55}
.exp-t{font-weight:700;color:var(--ac);margin-bottom:6px}
.exp ul{padding-left:18px}
.q-foot{padding:14px 28px;border-top:1px solid var(--bd);display:flex;justify-content:space-between;background:rgba(0,0,0,.2)}
#screen-result{align-items:center;justify-content:center}
.res-box{background:var(--sf);border:1px solid var(--bd);border-radius:20px;padding:34px;width:100%;max-width:460px;text-align:center}
.res-box h2{margin:8px 0 20px;font-size:22px}
.ring{width:116px;height:116px;border-radius:50%;border:4px solid var(--ac);display:flex;flex-direction:column;align-items:center;justify-content:center;margin:0 auto 22px}
.ring strong{font-size:32px;color:var(--ac)}
.ring span{font-size:10px;color:var(--mt)}
.res-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-bottom:22px}
.r-item{background:rgba(255,255,255,.04);padding:12px;border-radius:11px}
.r-item strong{display:block;font-size:19px;margin-bottom:3px}
.r-item span{font-size:12px;color:var(--mt)}
.r-item.ok strong{color:var(--ok)}
.r-item.err strong{color:var(--er)}"""

with open(os.path.join(WEB_DIR, "style.css"), "w", encoding="utf-8") as f:
    f.write(css_content)

# 3. Tạo file app.js
js_content = r"""const CHAPTERS=[
  {code:'MAU',file:'chuong_1_sinh_ly_mau.json',num:'01',tag:'CHƯƠNG I',en:'BLOOD SYSTEM',title:'Sinh lý Hệ Máu',desc:'Cơ chế đông cầm máu, nhóm máu hệ ABO/Rh, hồng cầu, bạch cầu và miễn dịch.'},
  {code:'TIM_MACH',file:'chuong_2_sinh_ly_tim_mach.json',num:'02',tag:'CHƯƠNG II',en:'CARDIOVASCULAR',title:'Sinh lý Tim mạch',desc:'Chu chuyển tim, điện thế hoạt động cơ tim, điều hòa huyết áp và vi tuần hoàn.'},
  {code:'HO_HAP',file:'chuong_3_sinh_ly_ho_hap.json',num:'03',tag:'CHƯƠNG III',en:'RESPIRATORY',title:'Sinh lý Hô hấp',desc:'Cơ học thông khí phổi, chất hoạt diện Surfactant và trao đổi khí phế nang.'},
  {code:'TIEU_HOA',file:'chuong_4_sinh_ly_tieu_hoa.json',num:'04',tag:'CHƯƠNG IV',en:'DIGESTIVE',title:'Sinh lý Tiêu hóa',desc:'Cơ chế bài tiết dịch vị, dịch tụy, mật, nhu động ruột và hấp thu dinh dưỡng.'},
  {code:'TIET_NIEU',file:'chuong_5_sinh_ly_tiet_nieu.json',num:'05',tag:'CHƯƠNG V',en:'RENAL SYSTEM',title:'Sinh lý Tiết niệu',desc:'Cơ chế lọc cầu thận, tái hấp thu ống thận và điều hòa thăng bằng kiềm toan.'},
  {code:'NOI_TIET',file:'chuong_6_sinh_ly_noi_tiet.json',num:'06',tag:'CHƯƠNG VI',en:'ENDOCRINE',title:'Sinh lý Nội tiết',desc:'Trục hạ đồi - tuyến yên - tuyến đích và cơ chế tác dụng của hormon.'},
  {code:'SINH_DUC',file:'chuong_7_sinh_ly_sinh_duc.json',num:'07',tag:'CHƯƠNG VII',en:'REPRODUCTIVE',title:'Sinh lý Sinh dục',desc:'Điều hòa nội tiết sinh sản nam và nữ, chu kỳ kinh nguyệt và thai kỳ.'},
  {code:'THAN_KINH',file:'chuong_8_sinh_ly_than_kinh.json',num:'08',tag:'CHƯƠNG VIII',en:'NEUROPHYSIOLOGY',title:'Sinh lý Thần kinh – Cơ',desc:'Điện thế nghỉ, dẫn truyền xung thần kinh, synap, co cơ vân và giác quan.'}
];

let bank=[],activeCode='MAU',mode='study',pool=[],idx=0,answers={},timer=null,timeLeft=900,tStart=0;

const go=id=>{
  document.querySelectorAll('.screen').forEach(s=>s.classList.remove('active'));
  document.getElementById(id).classList.add('active');
};

async function init(){
  const res=await Promise.all(CHAPTERS.map(c=>fetch(c.file+'?v='+Date.now()).then(r=>r.ok?r.json():[]).catch(()=>[])));
  bank=res.flat();
  if(!bank.length){
    const fb=await fetch('questions.json?v='+Date.now()).then(r=>r.ok?r.json():[]).catch(()=>[]);
    bank=fb;
  }
  document.getElementById('chap-list').innerHTML=CHAPTERS.map(c=>{
    const cnt=bank.filter(q=>q.chapter===c.code).length;
    return `<div class="chap-item" data-code="${c.code}" onclick="pick('${c.code}')"><span>${c.num}. ${c.title.replace('Sinh lý ','')}</span><small>${cnt}</small></div>`;
  }).join('');
  pick('MAU');
}

function pick(code){
  activeCode=code;
  const c=CHAPTERS.find(x=>x.code===code),cnt=bank.filter(q=>q.chapter===code).length;
  document.querySelectorAll('.chap-item').forEach(e=>e.classList.toggle('active',e.dataset.code===code));
  document.querySelectorAll('.hotspot').forEach(e=>e.classList.toggle('active',e.dataset.ch===code));
  document.getElementById('hdr-chap').textContent=`CHƯƠNG ${c.num} — ${c.title.toUpperCase()}`;
  document.getElementById('watermark').textContent=c.en;
  document.getElementById('sum-tag').textContent=c.tag;
  document.getElementById('sum-title').textContent=c.title;
  document.getElementById('sum-desc').textContent=c.desc;
  document.getElementById('sum-cnt').textContent=`${cnt} câu hỏi`;
}

function start(m){
  mode=m;
  const list=bank.filter(q=>q.chapter===activeCode);
  if(!list.length)return alert('Chưa có câu hỏi!');
  pool=m==='exam'?[...list].sort(()=>Math.random()-.5).slice(0,20):[...list];
  idx=0;answers={};tStart=Date.now();
  const c=CHAPTERS.find(x=>x.code===activeCode);
  document.getElementById('q-chap').textContent=`${c.tag}: ${c.title}`;
  const tag=document.getElementById('mode-tag'),tm=document.getElementById('timer');
  clearInterval(timer);
  if(m==='exam'){
    tag.textContent='THI THỬ';
    tag.classList.add('exam');
    tm.classList.remove('hidden','danger');
    timeLeft=900;
    clock();
    timer=setInterval(()=>{
      timeLeft--;
      clock();
      if(timeLeft<=30)tm.classList.add('danger');
      if(timeLeft<=0){clearInterval(timer);submit();}
    },1000);
  }else{
    tag.textContent='BẮT ĐẦU HỌC';
    tag.classList.remove('exam');
    tm.classList.add('hidden');
  }
  go('screen-quiz');
  renderQ();
}

function clock(){
  document.getElementById('timer').textContent=`${String(Math.floor(timeLeft/60)).padStart(2,'0')}:${String(timeLeft%60).padStart(2,'0')}`;
}

function renderQ(){
  const q=pool[idx],tot=pool.length,pk=answers[idx],ABC=['A','B','C','D','E'];
  document.getElementById('p-fill').style.width=`${((idx+1)/tot)*100}%`;
  document.getElementById('q-num').textContent=`Câu ${String(idx+1).padStart(2,'0')} / ${String(tot).padStart(2,'0')}`;
  document.getElementById('q-src').textContent=q.source||'Sinh lý học';
  document.getElementById('q-text').innerHTML=q.question;
  document.getElementById('q-opts').innerHTML=q.options.map((o,i)=>{
    let cls='opt-btn';
    if(pk!==undefined){
      if(mode==='study')cls+=i===q.answer?' correct':(i===pk?' wrong':'');
      else if(i===pk)cls+=' selected';
    }
    return `<button class="${cls}" ${mode==='study'&&pk!==undefined?'disabled':''} onclick="choose(${i})"><strong>${ABC[i]}.</strong> ${o}</button>`;
  }).join('');
  const exp=document.getElementById('q-exp');
  if(mode==='study'&&pk!==undefined){
    document.getElementById('q-exp-b').innerHTML=q.explanation||'Chưa có giải thích.';
    exp.classList.remove('hidden');
  }else exp.classList.add('hidden');
  document.getElementById('btn-prev').style.visibility=idx===0?'hidden':'visible';
  document.getElementById('btn-next').textContent=idx===tot-1?'Hoàn thành ✓':'Câu tiếp theo →';
  if(window.MathJax && MathJax.typesetPromise)MathJax.typesetPromise();
}

function choose(i){answers[idx]=i;renderQ();}

function submit(){
  clearInterval(timer);
  const ok=pool.reduce((s,q,i)=>s+(answers[i]===q.answer?1:0),0),tot=pool.length,sec=Math.floor((Date.now()-tStart)/1000),c=CHAPTERS.find(x=>x.code===activeCode);
  document.getElementById('res-chap').textContent=`${c.tag}: ${c.title}`;
  document.getElementById('res-score').textContent=((ok/tot)*10).toFixed(1);
  document.getElementById('res-ok').textContent=`${ok}/${tot}`;
  document.getElementById('res-err').textContent=`${tot-ok}`;
  document.getElementById('res-time').textContent=`${String(Math.floor(sec/60)).padStart(2,'0')}:${String(sec%60).padStart(2,'0')}`;
  go('screen-result');
}

document.querySelectorAll('.hotspot').forEach(b=>b.addEventListener('click',()=>pick(b.dataset.ch)));
document.getElementById('btn-study').addEventListener('click',()=>start('study'));
document.getElementById('btn-exam').addEventListener('click',()=>start('exam'));
document.getElementById('btn-back').addEventListener('click',()=>{clearInterval(timer);go('screen-explore')});
document.getElementById('btn-prev').addEventListener('click',()=>{if(idx>0){idx--;renderQ()}});
document.getElementById('btn-next').addEventListener('click',()=>{if(idx<pool.length-1){idx++;renderQ()}else submit()});
document.getElementById('btn-retry').addEventListener('click',()=>start(mode));
document.getElementById('btn-home').addEventListener('click',()=>go('screen-explore'));

init();"""

with open(os.path.join(WEB_DIR, "app.js"), "w", encoding="utf-8") as f:
    f.write(js_content)

print("🎉 HOÀN TẤT! Mở http://localhost:8080/ và nhấn Ctrl+Shift+R ngay nhé!")