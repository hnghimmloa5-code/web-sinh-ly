const CHAPTERS=[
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

init();