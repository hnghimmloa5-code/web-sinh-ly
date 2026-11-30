const chapters = [
    { code: 'MAU', name: 'Máu', english: 'Hematology', roman: '01', icon: '◉', description: 'Thành phần hữu hình của máu, miễn dịch, nhóm máu và cơ chế cầm máu - đông máu.', position: ['43%', '43%'] },
    { code: 'TIM_MACH', name: 'Tim mạch', english: 'Cardiovascular system', roman: '02', icon: '♥', description: 'Chu chuyển tim, huyết động học, điều hòa huyết áp và vận chuyển máu đến các mô.', position: ['58%', '38%'] },
    { code: 'HO_HAP', name: 'Hô hấp', english: 'Respiratory system', roman: '03', icon: '◌', description: 'Thông khí phổi, trao đổi khí, vận chuyển oxy và điều hòa hô hấp.', position: ['45%', '39%'] },
    { code: 'TIEU_HOA', name: 'Tiêu hóa', english: 'Digestive system', roman: '04', icon: '⌁', description: 'Vận động ống tiêu hóa, bài tiết dịch tiêu hóa và hấp thu chất dinh dưỡng.', position: ['50%', '62%'] },
    { code: 'THAN_NIEU', name: 'Thận - niệu', english: 'Renal system', roman: '05', icon: '◈', description: 'Lọc cầu thận, tái hấp thu, bài tiết và vai trò điều hòa nội môi của thận.', position: ['56%', '70%'] },
    { code: 'NOI_TIET', name: 'Nội tiết', english: 'Endocrine system', roman: '06', icon: '✳', description: 'Các hormone và cơ chế phối hợp điều hòa chuyển hóa, tăng trưởng và cân bằng nội môi.', position: ['51%', '53%'] },
    { code: 'SINH_SAN', name: 'Sinh sản', english: 'Reproductive system', roman: '07', icon: '○', description: 'Điều hòa nội tiết sinh dục, chức năng sinh sản và các giai đoạn của chu kỳ sinh sản.', position: ['50%', '82%'] },
    { code: 'THAN_KINH', name: 'Thần kinh', english: 'Nervous system', roman: '08', icon: '⌘', description: 'Điện thế hoạt động, dẫn truyền thần kinh và sự phối hợp hoạt động của hệ thần kinh.', position: ['50%', '17%'] }
];

let bank = [];
let list = [];
let activeChapter = 'TIM_MACH';
let index = 0;
let selected = null;
let checked = false;
let finishedExam = false;
let answered = new Map();
let pdfObjectUrl = null;

const $ = id => document.getElementById(id);
const letters = ['A', 'B', 'C', 'D', 'E'];

function normalizeText(text) {
    return (text || '')
        .normalize('NFKD')
        .replace(/[\u0300-\u036f]/g, '')
        .toLowerCase()
        .replace(/[^a-z0-9]/g, '');
}

function normalizeChapter(question) {
    const raw = String(question.chapter || '').toUpperCase();
    const code = chapters.find(chapter => chapter.code === raw);
    if (code) return code.code;

    const value = normalizeText(`${question.chapter || ''} ${question.chapterName || ''}`);
    const aliases = [
        ['THAN_KINH', ['thankinh']],
        ['THAN_NIEU', ['thannieu', 'tietnieu', 'than']],
        ['TIM_MACH', ['timmach', 'tuanhoan']],
        ['HO_HAP', ['hohap']],
        ['TIEU_HOA', ['tieuhoa']],
        ['NOI_TIET', ['noitiet']],
        ['SINH_SAN', ['sinhsan', 'sinhduc']],
        ['MAU', ['mau']]
    ];
    const match = aliases.find(([, terms]) => terms.some(term => value.includes(term)));
    if (match) return match[0];
    throw new Error(`Không nhận diện được chương của câu hỏi: ${question.chapter || question.chapterName || '(trống)'}`);
}

function normalizeQuestion(question, questionIndex) {
    if (!question || typeof question !== 'object' || Array.isArray(question)) {
        throw new Error(`Câu ${questionIndex + 1} không đúng định dạng.`);
    }
    if (typeof question.question !== 'string' || !question.question.trim()) {
        throw new Error(`Câu ${questionIndex + 1} đang thiếu nội dung.`);
    }
    const options = question.options || [];
    const type = question.type || (options.length >= 2 ? 'multiple_choice' : 'short_answer');
    if (type === 'short_answer') {
        if (!Array.isArray(options) || options.length ||
            typeof question.answerText !== 'string' || !question.answerText.trim()) {
            throw new Error(`Câu trả lời ngắn ${questionIndex + 1} cần có đáp án dạng văn bản.`);
        }
    } else if (!Array.isArray(options) || options.length < 2 ||
        options.some(option => typeof option !== 'string')) {
        throw new Error(`Câu ${questionIndex + 1} cần có ít nhất hai lựa chọn dạng văn bản.`);
    }

    const answer = type === 'short_answer' || question.answer === null || question.answer === undefined || question.answer === ''
        ? null
        : Number(question.answer);
    if (answer !== null && (!Number.isInteger(answer) || answer < 0 || answer >= options.length)) {
        throw new Error(`Đáp án của câu ${questionIndex + 1} nằm ngoài danh sách lựa chọn.`);
    }

    const chapter = normalizeChapter(question);
    return {
        ...question,
        type,
        options,
        chapter,
        chapterName: question.chapterName || `Chương ${chapters.find(item => item.code === chapter).name}`,
        source: question.source || question.source_page || 'Tài liệu PDF',
        answer
    };
}

function uniqueQuestions(questions) {
    const seen = new Set();
    return questions.filter(question => {
        const key = questionKey(question);
        if (!key || seen.has(key)) return false;
        seen.add(key);
        return true;
    });
}

async function fetchQuestionList(url) {
    const response = await fetch(url);
    if (!response.ok) throw new Error(`${url}: HTTP ${response.status}`);
    const data = await response.json();
    if (!Array.isArray(data)) throw new Error(`${url}: dữ liệu không phải danh sách câu hỏi`);
    return data.map(normalizeQuestion);
}

async function loadBank() {
    const errors = [];
    for (const url of ['./questions.json', '/api/questions?chapter=ALL']) {
        try {
            bank = uniqueQuestions(await fetchQuestionList(url));
            updateChapterDetails();
            applyFilters();
            return;
        } catch (error) {
            errors.push(error.message);
        }
    }
    $('bankCount').textContent = 'Không tải được dữ liệu';
    $('questionText').textContent = `Không thể nạp ngân hàng câu hỏi. ${errors.join(' · ')}`;
    $('options').replaceChildren();
    $('questionNumber').textContent = '—';
}

function questionKey(question) {
    return `${question.chapter}:${normalizeText(question.question)}:${normalizeText((question.options || []).join(' '))}`;
}

function setActiveChapter(code) {
    activeChapter = code;
    finishedExam = false;
    updateChapterDetails();
    applyFilters();
}

function applyFilters() {
    const term = $('searchInput').value.trim().toLocaleLowerCase('vi');
    list = bank.filter(question => {
        const matchesChapter = activeChapter === 'ALL' || question.chapter === activeChapter;
        const searchable = `${question.question} ${question.options.join(' ')} ${question.explanation || ''}`
            .replace(/<[^>]*>/g, ' ')
            .toLocaleLowerCase('vi');
        return matchesChapter && (!term || searchable.includes(term));
    });
    index = 0;
    finishedExam = false;
    restoreQuestionState();
    render();
}

function restoreQuestionState() {
    const question = list[index];
    const saved = question ? answered.get(questionKey(question)) : null;
    selected = saved ? saved.selected : null;
    checked = Boolean(saved);
}

function renderChapterList() {
    const root = $('chapterList');
    root.replaceChildren();
    chapters.forEach((chapter, chapterIndex) => {
        const items = bank.filter(question => question.chapter === chapter.code);
        const completed = items.filter(question => answered.has(questionKey(question))).length;
        const button = document.createElement('button');
        button.type = 'button';
        button.className = `chapter-item${activeChapter === chapter.code ? ' active' : ''}`;
        button.dataset.chapter = chapter.code;
        button.setAttribute('aria-pressed', String(activeChapter === chapter.code));

        const state = document.createElement('span');
        state.className = `chapter-state${completed === items.length && items.length ? ' complete' : ''}`;
        state.textContent = completed === items.length && items.length ? '✓' : String(chapterIndex + 1).padStart(2, '0');
        const content = document.createElement('span');
        content.className = 'chapter-copy';
        const chapterName = document.createElement('small');
        chapterName.textContent = `CHƯƠNG ${chapter.roman}`;
        const name = document.createElement('b');
        name.textContent = chapter.name;
        content.append(chapterName, name);
        const count = document.createElement('span');
        count.className = 'chapter-total';
        count.textContent = String(items.length);
        button.append(state, content, count);
        button.addEventListener('click', () => setActiveChapter(chapter.code));
        root.appendChild(button);
    });
    $('chapterCount').textContent = String(chapters.length).padStart(2, '0');
    document.querySelectorAll('.system-shortcuts [data-chapter]').forEach(button => {
        button.classList.toggle('selected', button.dataset.chapter === activeChapter);
    });
}

function updateChapterDetails() {
    const chapter = chapters.find(item => item.code === activeChapter);
    const isAll = activeChapter === 'ALL';
    const title = isAll ? 'Sinh lý' : chapter.name;
    const subtitle = isAll ? 'Human physiology' : chapter.english;
    const description = isAll
        ? 'Khám phá các hệ cơ quan và củng cố kiến thức sinh lý học qua ngân hàng câu hỏi ôn tập.'
        : chapter.description;
    const chapterNumber = isAll ? 'TẤT CẢ CHUYÊN ĐỀ' : `CHƯƠNG ${chapter.roman}`;
    const questionCount = isAll ? bank.length : bank.filter(question => question.chapter === activeChapter).length;

    $('breadcrumbChapter').textContent = isAll ? 'Tất cả chuyên đề' : chapter.name;
    $('stageIndex').textContent = chapterNumber;
    $('stageCaption').textContent = isAll ? 'Human physiology / Body systems' : `${chapter.name} / ${subtitle}`;
    $('hotspotLabel').textContent = isAll ? 'Hệ cơ quan' : title;
    $('anatomyHotspot').style.left = chapter ? chapter.position[0] : '58%';
    $('anatomyHotspot').style.top = chapter ? chapter.position[1] : '38%';
    $('systemTitle').textContent = isAll ? 'Cơ thể người' : title;
    $('systemSubtitle').textContent = subtitle;
    $('systemDescription').textContent = description;
    $('quizTitle').textContent = isAll ? 'Câu hỏi sinh lý học' : `Câu hỏi ${chapter.name.toLowerCase()}`;
    $('chapterPill').textContent = isAll ? 'TẤT CẢ' : chapter.name.toUpperCase();
    $('stageQuestionCount').textContent = `${questionCount} CÂU HỎI`;
    $('mechanismNote').textContent = description;
    renderChapterList();
}

function render() {
    const chapterName = activeChapter === 'ALL'
        ? 'tất cả chuyên đề'
        : chapters.find(chapter => chapter.code === activeChapter).name.toLowerCase();
    $('bankCount').textContent = `${list.length} câu trong ${chapterName} · ${bank.length} câu đã nạp`;

    if (!list.length) {
        $('questionText').textContent = 'Không tìm thấy câu hỏi phù hợp.';
        $('options').replaceChildren();
        $('questionNumber').textContent = '—';
        $('sourcePage').textContent = '';
        $('feedback').classList.add('hidden');
        $('prevBtn').disabled = true;
        $('checkBtn').disabled = true;
        $('nextBtn').disabled = true;
        updateProgress();
        return;
    }

    $('checkBtn').disabled = false;
    $('nextBtn').disabled = false;
    const question = list[index];
    $('questionNumber').textContent = String(index + 1).padStart(2, '0');
    $('chapterPill').textContent = chapters.find(chapter => chapter.code === question.chapter).name.toUpperCase();
    $('sourcePage').textContent = `Nguồn: ${question.source}`;
    $('questionText').textContent = question.question;
    $('options').replaceChildren();

    if (question.type === 'short_answer') {
        const input = document.createElement('textarea');
        input.className = 'short-answer-input';
        input.rows = 3;
        input.placeholder = 'Nhập câu trả lời...';
        input.value = typeof selected === 'string' ? selected : '';
        input.disabled = checked;
        input.addEventListener('input', () => { selected = input.value; });
        $('options').appendChild(input);
    } else {
        question.options.forEach((option, optionIndex) => {
            const button = document.createElement('button');
            button.type = 'button';
            button.className = 'option';
            button.disabled = checked;
            button.setAttribute('aria-pressed', String(selected === optionIndex));
            if (selected === optionIndex) button.classList.add('selected');
            if (checked && (!isExamMode() || finishedExam) && question.answer !== null) {
                if (optionIndex === question.answer) button.classList.add('correct');
                else if (optionIndex === selected) button.classList.add('wrong');
            }

            const letter = document.createElement('span');
            letter.className = 'option-letter';
            letter.textContent = letters[optionIndex] || String(optionIndex + 1);
            const text = document.createElement('span');
            text.textContent = option;
            button.append(letter, text);
            button.addEventListener('click', () => choose(optionIndex));
            $('options').appendChild(button);
        });
    }

    $('prevBtn').disabled = index === 0;
    $('nextBtn').textContent = index === list.length - 1
        ? (isExamMode() ? 'Nộp bài →' : 'Kết thúc →')
        : 'Câu tiếp →';
    $('checkBtn').textContent = isExamMode() ? 'Ghi nhận đáp án' : 'Kiểm tra đáp án';
    if (checked) showFeedback(question);
    else $('feedback').classList.add('hidden');
    updateProgress();
}

function choose(optionIndex) {
    if (checked) return;
    selected = optionIndex;
    render();
}

function checkAnswer() {
    if (!list.length || checked) return;
    if (selected === null || typeof selected === 'string' && !selected.trim()) {
        $('feedback').textContent = 'Hãy chọn một phương án trước.';
        $('feedback').classList.remove('hidden');
        return;
    }
    checked = true;
    const question = list[index];
    answered.set(questionKey(question), {
        selected,
        correct: question.type === 'short_answer'
            ? isCorrectAnswer(question, selected)
            : question.answer === null ? null : Number(question.answer) === selected
    });
    render();
}

function isCorrectAnswer(question, value) {
    if (question.type === 'short_answer') {
        const accepted = [question.answerText, ...(question.acceptableAnswers || [])]
            .filter(answer => typeof answer === 'string' && answer.trim());
        const response = normalizeText(String(value));
        return Boolean(response) && accepted.some(answer => normalizeText(answer) === response);
    }
    return question.answer !== null && Number(question.answer) === Number(value);
}

function showFeedback(question) {
    const feedback = $('feedback');
    feedback.replaceChildren();
    feedback.classList.remove('hidden');

    if (isExamMode() && !finishedExam) {
        feedback.textContent = 'Đã ghi nhận lựa chọn. Đáp án và giải thích sẽ hiển thị sau khi kết thúc lượt thi.';
        return;
    }

    const note = document.createElement('strong');
    if (question.type === 'short_answer') {
        note.textContent = isCorrectAnswer(question, selected)
            ? 'Chính xác! '
            : `Chưa chính xác. Đáp án tham khảo: ${question.answerText}. `;
    } else if (question.answer === null) {
        note.textContent = 'Câu này chưa có đáp án được xác minh trong dữ liệu.';
    } else {
        note.textContent = isCorrectAnswer(question, selected)
            ? 'Chính xác! '
            : `Chưa chính xác. Đáp án: ${letters[Number(question.answer)] || Number(question.answer) + 1}. `;
    }
    feedback.appendChild(note);

    if (finishedExam && index === list.length - 1) {
        const correct = [...answered.values()].filter(result => result.correct === true).length;
        const total = [...answered.values()].filter(result => result.correct !== null).length;
        const result = document.createElement('p');
        result.textContent = `Kết thúc lượt thi: ${correct}/${total} câu đúng có đáp án xác minh.`;
        feedback.appendChild(result);
    }

    if (question.explanation) {
        const explanation = document.createElement('div');
        explanation.className = 'explanation';
        appendSafeMarkup(explanation, String(question.explanation));
        feedback.appendChild(explanation);
    }
}

function appendSafeMarkup(target, markup) {
    const parsed = new DOMParser().parseFromString(markup, 'text/html');
    const allowedTags = new Set(['UL', 'OL', 'LI', 'STRONG', 'B', 'EM', 'I', 'P', 'BR', 'SUB', 'SUP', 'CODE']);

    function copyNode(node, parent) {
        if (node.nodeType === Node.TEXT_NODE) {
            parent.appendChild(document.createTextNode(node.textContent));
            return;
        }
        if (node.nodeType !== Node.ELEMENT_NODE) return;
        if (!allowedTags.has(node.tagName)) {
            node.childNodes.forEach(child => copyNode(child, parent));
            return;
        }
        const safeElement = document.createElement(node.tagName.toLowerCase());
        node.childNodes.forEach(child => copyNode(child, safeElement));
        parent.appendChild(safeElement);
    }

    parsed.body.childNodes.forEach(node => copyNode(node, target));
}

function moveQuestion(delta) {
    const nextIndex = index + delta;
    if (nextIndex < 0 || nextIndex >= list.length) return;
    index = nextIndex;
    restoreQuestionState();
    render();
}

function finishCurrentList() {
    if (isExamMode()) {
        finishedExam = true;
        render();
        return;
    }
    $('feedback').textContent = 'Bạn đã đi hết danh sách câu hỏi đang lọc.';
    $('feedback').classList.remove('hidden');
}

function isExamMode() {
    return $('modeFilter').value === 'exam';
}

function updateProgress() {
    const total = bank.length;
    const done = [...answered.values()];
    const correct = done.filter(result => result.correct === true).length;
    const ratio = total ? (done.length / total) * 100 : 0;
    const daily = Math.min(done.length, 10);
    const dailyPercent = daily * 10;

    $('answeredCount').textContent = String(done.length);
    $('correctCount').textContent = done.some(result => result.correct !== null) ? String(correct) : '—';
    $('progressBar').style.width = `${list.length ? ((index + 1) / list.length) * 100 : 0}%`;
    $('courseProgressText').textContent = `${done.length} / ${total} câu`;
    $('courseProgressBar').style.width = `${ratio}%`;
    $('courseQuestionTotal').textContent = String(total);
    $('dailyCount').textContent = `${daily} / 10`;
    $('dailyPercent').textContent = `${dailyPercent}%`;
    $('dailyRing').style.setProperty('--goal-progress', `${dailyPercent * 3.6}deg`);
    $('statTotal').textContent = String(total);
    $('statDone').textContent = String(done.length);
    $('statCorrect').textContent = String(correct);
    renderChapterList();
    renderChapterStats();
}

function renderChapterStats() {
    const root = $('chapterStats');
    root.replaceChildren();
    chapters.forEach(chapter => {
        const questions = bank.filter(question => question.chapter === chapter.code);
        const completed = questions.filter(question => answered.has(questionKey(question))).length;
        const row = document.createElement('div');
        row.className = 'chapter-stat-row';
        const label = document.createElement('span');
        label.textContent = chapter.name;
        const track = document.createElement('span');
        track.className = 'mini-track';
        const fill = document.createElement('i');
        fill.style.width = `${questions.length ? (completed / questions.length) * 100 : 0}%`;
        track.appendChild(fill);
        const count = document.createElement('b');
        count.textContent = `${completed}/${questions.length}`;
        row.append(label, track, count);
        root.appendChild(row);
    });
}

function scrollToSection(id) {
    $(id).scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function shuffleList() {
    for (let i = list.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [list[i], list[j]] = [list[j], list[i]];
    }
    index = 0;
    finishedExam = false;
    restoreQuestionState();
    render();
}

function updateMechanismNote() {
    const note = $('mechanismNote');
    note.classList.toggle('hidden');
}

function toggleNotes() {
    const panel = $('notesPanel');
    panel.classList.toggle('hidden');
    $('notesInput').value = localStorage.getItem(`physiolab-notes-${activeChapter}`) || '';
}

async function uploadQuestionBank(file) {
    const data = JSON.parse(await file.text());
    if (!Array.isArray(data) || data.length === 0) {
        throw new Error('Tệp JSON cần chứa danh sách câu hỏi không rỗng.');
    }
    bank = uniqueQuestions(data.map(normalizeQuestion));
    answered.clear();
    renderChapterList();
    updateChapterDetails();
    applyFilters();
    $('uploadStatus').textContent = `Đã nạp ${bank.length} câu hợp lệ.`;
}

function previewPdf(file) {
    if (file.type !== 'application/pdf' && !file.name.toLowerCase().endsWith('.pdf')) {
        throw new Error('Vui lòng chọn tệp PDF.');
    }
    if (pdfObjectUrl) URL.revokeObjectURL(pdfObjectUrl);
    pdfObjectUrl = URL.createObjectURL(file);
    const iframe = document.createElement('iframe');
    iframe.title = `Xem trước ${file.name}`;
    iframe.src = pdfObjectUrl;
    $('pdfBox').replaceChildren(iframe);
    $('pdfBox').classList.remove('hidden');
    $('pdfStatus').textContent = file.name;
}

document.querySelectorAll('.nav-link').forEach(button => {
    button.addEventListener('click', () => {
        document.querySelectorAll('.nav-link').forEach(item => item.classList.remove('active'));
        button.classList.add('active');
        scrollToSection(button.dataset.target);
    });
});

document.querySelectorAll('.system-shortcuts [data-chapter]').forEach(button => {
    button.addEventListener('click', () => setActiveChapter(button.dataset.chapter));
});

$('searchInput').addEventListener('input', applyFilters);
$('modeFilter').addEventListener('change', () => {
    finishedExam = false;
    restoreQuestionState();
    render();
});
$('checkBtn').addEventListener('click', checkAnswer);
$('nextBtn').addEventListener('click', () => {
    if (index < list.length - 1) moveQuestion(1);
    else finishCurrentList();
});
$('prevBtn').addEventListener('click', () => moveQuestion(-1));
$('resetBtn').addEventListener('click', () => {
    answered.clear();
    index = 0;
    finishedExam = false;
    restoreQuestionState();
    render();
});
$('shuffleBtn').addEventListener('click', shuffleList);
$('mechanismBtn').addEventListener('click', updateMechanismNote);
$('notesBtn').addEventListener('click', toggleNotes);
$('saveNoteBtn').addEventListener('click', () => {
    localStorage.setItem(`physiolab-notes-${activeChapter}`, $('notesInput').value);
    $('saveNoteBtn').textContent = 'Đã lưu ✓';
});
$('allQuestionsBtn').addEventListener('click', () => {
    setActiveChapter('ALL');
    scrollToSection('questionArea');
});
$('quizNowBtn').addEventListener('click', () => scrollToSection('questionArea'));
$('continueBtn').addEventListener('click', () => scrollToSection('questionArea'));
$('jsonUpload').addEventListener('change', async event => {
    const file = event.target.files[0];
    if (!file) return;
    try {
        await uploadQuestionBank(file);
    } catch (error) {
        $('uploadStatus').textContent = `Lỗi: ${error.message}`;
    }
    event.target.value = '';
});
$('pdfUpload').addEventListener('change', event => {
    const file = event.target.files[0];
    if (!file) return;
    try {
        previewPdf(file);
    } catch (error) {
        $('pdfStatus').textContent = `Lỗi: ${error.message}`;
    }
    event.target.value = '';
});

updateChapterDetails();
loadBank();
