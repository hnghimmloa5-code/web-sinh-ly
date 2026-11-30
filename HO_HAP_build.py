import json
import re
from pathlib import Path

src = Path(r"C:\Users\ADMIN\.copilot\session-state\5ba9cd5a-3f4f-4c14-8ccb-aebd92e798fd\files\pdf-chapter-inputs\HO_HAP.txt")
out = Path(r"C:\Users\ADMIN\.copilot\session-state\5ba9cd5a-3f4f-4c14-8ccb-aebd92e798fd\files\pdf-chapter-solutions\HO_HAP.json")

text = src.read_text(encoding="utf-8")
question_text = text.split("######## ANSWER PAGES", 1)[0]

def clean_lines(s):
    lines = s.strip().splitlines()
    kept = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if line.startswith("--- PDF_PAGE") or line.startswith("########"):
            continue
        if "Downloadsachyhoc.com" in line or line.startswith("YHDP ") or line == "oor":
            continue
        if re.fullmatch(r"\d+", line):
            continue
        kept.append(line)
    return " ".join(kept)

def clean(v):
    v = clean_lines(v)
    v = re.sub(r"\bthỏ\b", "thở", v)
    v = re.sub(r"\bthổ\b", "thở", v)
    v = re.sub(r"\bđể\b", "để", v)
    v = re.sub(r"\s+", " ", v).strip()
    return v

page_ranges = [
(1,4,54),(5,9,55),(10,15,56),(16,20,57),(21,25,58),(26,30,59),
(31,31,59),(32,36,60),(37,39,61),(40,41,61),(42,46,62),(47,50,63),(51,52,63),
(53,57,64),(58,62,65),(63,68,66),(69,69,67),(70,91,67),
(92,114,68),(115,120,69)
]

page_sections = {}
page_offsets = {}
for m in re.finditer(r"(?m)^--- PDF_PAGE (\d+) ---\s*$", question_text):
    p = int(m.group(1))
    next_m = re.search(r"(?m)^--- PDF_PAGE \d+ ---\s*$", question_text[m.end():])
    end = m.end() + next_m.start() if next_m else len(question_text)
    page_sections[p] = question_text[m.end():end]
    page_offsets[p] = m.end()

question_page = {}
for lo, hi, p in page_ranges:
    for n in range(lo, hi+1):
        question_page[n] = p

starts = {}
for n, p in question_page.items():
    section = page_sections.get(p, "")
    m = re.search(rf"(?m)^{n}\.{{1,3}}\s*", section)
    if m:
        class MatchPos:
            end = m.end() + page_offsets[p]
            start = m.start() + page_offsets[p]
        starts[n] = MatchPos()

segments = {}
ordered_starts = sorted(starts, key=lambda n: starts[n].start)
for i, n in enumerate(ordered_starts):
    start = starts[n].end
    end = starts[ordered_starts[i+1]].start if i+1 < len(ordered_starts) else len(question_text)
    segments[n] = question_text[start:end]

keys = {
1:"C",2:"D",3:"D",4:"D",5:"A",6:"C",7:"C",8:"A",9:"C",10:"D",
11:"D",12:"C",13:"D",14:"E",15:"E",16:"B",17:"E",18:"E",19:"A",20:"B",
21:"D",22:"D",23:"D",24:"D",25:"E",26:"C",27:"C",28:"D",29:"D",30:"C",
31:"B",32:"E",33:"D",34:"A",35:"D",36:"D",37:"D",38:"B",39:"D",40:"E",
41:"E",42:"D",43:"C",44:"C",45:"C",46:"E",47:"E",48:"A",49:"D",50:"D",
51:"A",52:"B",53:"B",54:"D",55:"D",56:"E",57:"D",58:"C",59:"C",60:"D",
61:"A",62:"E",63:"C",64:"E",65:"E",66:"D",67:"A",68:"E",69:"A"
}

def source_page(n):
    for lo, hi, p in page_ranges:
        if lo <= n <= hi:
            return p
    return 69

short_answers = {
70:"Bộ máy hô hấp có các chức năng hô hấp, điều nhiệt, thăng bằng acid-base, nội tiết và một số chức năng khác.",
71:"Hai thành phần quan trọng cấu tạo nên lồng ngực là xương sườn và các cơ hô hấp.",
72:"Gãy xương sườn làm hạn chế thay đổi kích thước lồng ngực, từ đó giảm co giãn của phổi và gây khó thở.",
73:"Đường dẫn khí dẫn không khí vào-ra phổi, điều hòa lượng không khí đi vào phổi, tăng khả năng trao đổi khí ở phế nang và bảo vệ phổi.",
74:"Hệ thống lông rung của niêm mạc đường dẫn khí lay động từ trong ra ngoài, đẩy bụi, vi khuẩn và chất dịch ứ đọng ra ngoài.",
75:"Thần kinh giao cảm kích thích thụ thể beta-adrenergic làm giãn cơ trơn Reissessen; thần kinh phó giao cảm kích thích thụ thể muscarinic làm co cơ.",
76:"Phổi có diện tích trao đổi rộng, mạng mạch máu phân bố phong phú và màng hô hấp rất mỏng.",
77:"Bệnh màng trong là hội chứng ở trẻ sơ sinh thiếu surfactant (đặc biệt trẻ non tháng): phế nang bị xẹp, vỡ hoặc tràn dịch, gây suy hô hấp nặng.",
78:"Áp suất âm khoang màng phổi do tính đàn hồi của nhu mô phổi và do thay đổi kích thước lồng ngực.",
79:"Thông khí làm đổi mới không khí trong phế nang, duy trì chênh lệch phân áp O₂ và CO₂ giữa phế nang và máu để trao đổi khí liên tục.",
80:"Cơ hoành có diện tích khoảng 250 cm²; hạ 1 cm làm tăng thể tích lồng ngực khoảng 250 ml; co tối đa có thể hạ 7-8 cm, làm tăng thể tích đến 2 lít.",
81:"Khoảng chết giải phẫu là thể tích không khí chứa trong đường dẫn khí, khoảng 150 ml. Khoảng chết sinh lý bằng khoảng chết giải phẫu cộng thể tích phế nang không tham gia trao đổi do bất thường.",
82:"Khoảng chết làm phần không khí hít vào không tham gia trao đổi, nên khoảng chết càng lớn thì thể tích không khí thực sự trao đổi càng giảm.",
83:"Thông khí phế nang = (700 - 160) × 20 = 540 × 20 = 10.800 ml/phút (10,8 lít/phút).",
84:"O₂ hòa tan tạo phân áp O₂ trong máu, tạo động lực khuếch tán; đây cũng là dạng O₂ trực tiếp trao đổi với mô.",
85:"CO₂ được vận chuyển dưới dạng hòa tan, kết hợp với hemoglobin và chủ yếu dưới dạng bicarbonate HCO₃⁻.",
86:"Hiệu ứng Bohr: tăng PCO₂ làm tăng phân ly oxyhemoglobin, giúp thải O₂ cho mô.",
87:"Hiệu ứng Haldane: tăng PO₂ làm tăng phân ly HbCO₂; giảm PO₂ làm tăng khả năng Hb kết hợp CO₂.",
88:"Điều hòa hô hấp là điều chỉnh hoạt động trung tâm hô hấp để nhịp hô hấp phù hợp với từng hoàn cảnh.",
89:"Trung tâm hô hấp gồm hai nhóm đối xứng ở hành cầu não, mỗi nhóm có trung tâm hít vào ở phần lưng hành não, trung tâm thở ra ở phần bụng hành não và trung tâm điều chỉnh ở cầu não.",
90:"Receptor hóa học ngoại vi nằm ở thể cảnh và thể chủ. Khi PO₂ giảm hoặc PCO₂/H⁺ tăng, receptor phát xung động qua dây IX/X đến hành não để tăng thông khí.",
91:"Ở suy hô hấp mạn, receptor CO₂/H⁺ có thể kém đáp ứng; O₂ khi đó trở thành kích thích hô hấp quan trọng. Cho O₂ liều cao ban đầu có thể đột ngột làm mất kích thích thiếu O₂ và gây ngưng thở.",
92:"CO₂ qua hàng rào máu não dễ dàng, kết hợp với nước tạo H₂CO₃ rồi phân ly ra H⁺; H⁺ kích thích receptor ở hành não, kích thích trung tâm hít vào và tăng thông khí.",
93:"Khi hít vào hết sức làm phế nang căng tối đa, receptor dây X ở thành phế nang phát xung hướng tâm ức chế trung tâm hít vào, chuyển sang thở ra để bảo vệ phổi.",
94:"Khi thân nhiệt tăng, vùng dưới đồi kích thích trung tâm hít vào làm tăng thông khí nhằm tỏa nhiệt.",
95:"Vỏ não điều khiển trung tâm hô hấp, tạo hô hấp chủ động như niệm, nói, luyện tập. Xúc cảm và trạng thái ngủ/gây mê có thể làm thay đổi hô hấp."
}

tf_keys = {
96:"S",97:"D",98:"D",99:"D",100:"S",101:"S",102:"S",103:"D",104:"S",105:"S",
106:"D",107:"S",108:"D",109:"D",110:"S",111:"D",112:"S",113:"S",114:"D",
115:"D",116:"S",117:"D",118:"D",119:"S",120:"S"
}

tf_explain = {
96:"HbO₂ là dạng vận chuyển O₂ chủ yếu nhưng không tạo phân áp O₂; dạng hòa tan mới tạo phân áp.",
97:"Tăng phân áp O₂ làm tăng bão hòa oxy của Hb.",
98:"Tăng PCO₂ làm dịch đường cong oxy-Hb sang phải, tăng phân ly HbO₂.",
99:"Không phải vì hiệu suất sử dụng O₂ cao; tế bào vỏ não nhạy cảm khi thiếu O₂.",
100:"Tăng PO₂ làm tăng kết hợp CO₂ với Hb theo hiệu ứng Haldane, không làm phân ly HbCO₂ tăng.",
101:"Trong điều kiện bình thường, thể tích O₂ lấy vào mô có thể lớn hơn thể tích CO₂ thải ra do tỷ lệ trao đổi hô hấp.",
102:"Trung tâm hô hấp gồm các trung tâm ở hành cầu não và không đơn giản là 3 trung tâm như phát biểu.",
103:"Trung tâm hít vào có tính tự động và là trung tâm quan trọng kích hoạt hô hấp bình thường.",
104:"Trong điều hòa bằng cơ chế thể dịch, H⁺ cũng quan trọng qua receptor hành não/ngoại vi; phát biểu nó ít quan trọng nhất là sai.",
105:"Khi PO₂ động mạch giảm dưới mức bình thường, receptor hóa học ngoại vi mới kích thích tăng thông khí.",
106:"Ở suy hô hấp mạn, cho O₂ liều cao đột ngột có thể làm mất kích thích thiếu O₂ và gây ngưng thở.",
107:"Trung tâm hít vào không có cơ chế ức chế trung tâm nuốt như phát biểu.",
108:"Vùng dưới đồi kích thích trung tâm hô hấp khi nhiệt độ tăng để tăng thông khí và tỏa nhiệt.",
109:"Thở ra bình thường chủ yếu thụ động do đàn hồi phổi và lồng ngực.",
110:"Vỏ não điều khiển hô hấp chủ động, nhưng phát biểu “nên ta có thể thở tự động” không chính xác.",
111:"Đường dẫn khí có chức năng bảo vệ phổi bằng lông rung, dịch nhầy và phản xạ.",
112:"Lông rung đẩy bụi và dịch nhầy ra khỏi đường dẫn khí, không đẩy ra khỏi phế nang.",
113:"Trao đổi khí không chỉ ở phế nang mà phải trong phế nang; phát biểu “chỉ xảy ra ở phế nang” sai.",
114:"Surfactant giảm căng bề mặt phế nang; bệnh tắc mạch phổi có thể làm suy giảm surfactant.",
115:"Hai lá màng phổi trượt lên nhau trong hô hấp.",
116:"Khi hít vào gắng sức, áp suất khoang màng phổi trở nên âm hơn, không tăng cao.",
117:"Áp suất âm khoang màng phổi giúp hút máu tĩnh mạch về tim trái.",
118:"Viêm thanh quản làm co kéo và hít vào sâu; áp suất khoang màng phổi âm hơn bình thường.",
119:"Hít vào bình thường là động tác chủ động nhờ cơ hoành và cơ hô hấp.",
120:"Khoảng chết sinh lý không chỉ là thể tích đường dẫn khí; phát biểu này sai."
}

acceptable = {}
for n, ans in short_answers.items():
    acceptable[n] = [ans]

out.parent.mkdir(parents=True, exist_ok=True)
items = []

for n in range(1,70):
    seg = segments[n]
    option_marks = list(re.finditer(r"(?m)^([A-E])\.\s*", seg))
    if not option_marks:
        continue
    question = clean(seg[:option_marks[0].start()])
    options = []
    for i, mark in enumerate(option_marks):
        a = mark.end()
        b = option_marks[i+1].start() if i+1 < len(option_marks) else len(seg)
        options.append(clean(seg[a:b]))
    letter = keys[n]
    idx = ord(letter)-ord("A")
    review = n in {1,9,44}
    items.append({
        "type":"multiple_choice",
        "chapter":"HO_HAP",
        "question":question,
        "options":options,
        "answer":idx,
        "explanation":f"Chọn {letter}. Theo sinh lý hô hấp, đáp án phù hợp là: {options[idx]}.",
        "source":f"Trang {source_page(n)}",
        "sourceQuestionNumber":n,
        "reviewRequired":review
    })

for n in range(70,96):
    seg = segments[n]
    question = clean(seg)
    ans = short_answers[n]
    items.append({
        "type":"short_answer",
        "chapter":"HO_HAP",
        "question":question,
        "options":[],
        "answer":None,
        "answerText":ans,
        "acceptableAnswers":acceptable[n],
        "explanation":ans,
        "source":f"Trang {source_page(n)}",
        "sourceQuestionNumber":n,
        "reviewRequired":False
    })

for n in range(96,121):
    seg = segments[n]
    line = clean(seg)
    line = re.sub(r"\s*[DĐ]/S\s*$", "", line)
    key = tf_keys[n]
    items.append({
        "type":"true_false",
        "chapter":"HO_HAP",
        "question":line,
        "options":["Đúng","Sai"],
        "answer":0 if key=="D" else 1,
        "explanation":tf_explain[n],
        "source":f"Trang {source_page(n)}",
        "sourceQuestionNumber":n,
        "reviewRequired":False
    })

items.sort(key=lambda x:x["sourceQuestionNumber"])
out.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")

nums = [x["sourceQuestionNumber"] for x in items]
missing = sorted(set(range(1,121))-set(nums))
uncertain = sorted(x["sourceQuestionNumber"] for x in items if x.get("reviewRequired"))
print(json.dumps({"count":len(items),"missing":missing,"uncertain":uncertain,"output":str(out)}, ensure_ascii=False))
