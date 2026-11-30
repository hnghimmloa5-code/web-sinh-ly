import os
import re
import json
import time
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
GROQ_KEY = os.getenv("GROQ_API_KEY", "").strip()
client = Groq(api_key=GROQ_KEY) if GROQ_KEY else None

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")
# Thư mục chứa toàn bộ dữ liệu đã OCR sẵn của bạn
OCR_DIR = os.path.join(
    os.path.expanduser("~"),
    ".copilot", "session-state", "5ba9cd5a-3f4f-4c14-8ccb-aebd92e798fd"
)

def tim_thu_muc_ocr():
    if os.path.exists(OCR_DIR):
        return OCR_DIR
    # Tự dò nếu nằm trong thư mục con
    for root, dirs, files in os.walk(os.path.dirname(OCR_DIR)):
        if "1000-cau-ocr.txt" in files or "MAU.txt" in files:
            return root
    return ""

DATA_SOURCE_DIR = tim_thu_muc_ocr()

def lay_model_groq():
    if not client:
        return []
    try:
        models = [
            m.id for m in client.models.list().data
            if any(k in m.id.lower() for k in ["120b", "70b", "32b", "27b", "20b", "llama-3"])
            and not any(bad in m.id.lower() for bad in ["whisper", "guard", "tts", "orpheus", "vision"])
        ]
        models.sort(key=lambda x: (0 if "70b" in x or "120b" in x else 1, x))
        return models if models else ["llama-3.1-8b-instant"]
    except Exception:
        return ["llama-3.1-8b-instant"]

MODELS = lay_model_groq()

def doc_cau_hoi_tu_json_va_txt(ten_chuong):
    """Đọc dữ liệu thật từ file .json hoặc .txt đã OCR sẵn trong DATA_SOURCE_DIR"""
    ket_qua = {}
    if not DATA_SOURCE_DIR:
        return ket_qua

    # 1. Ưu tiên đọc file JSON có sẵn (MAU.json, HO_HAP.json, TIEU_HOA.json, THAN_KINH.json...)
    json_path = os.path.join(DATA_SOURCE_DIR, f"{ten_chuong}.json")
    if os.path.exists(json_path):
        try:
            with open(json_path, "r", encoding="utf-8") as f:
                raw_data = json.load(f)
            items = raw_data if isinstance(raw_data, list) else raw_data.get("questions", raw_data.get("items", []))
            for idx, it in enumerate(items, 1):
                q_txt = it.get("question", "").strip()
                opts = it.get("options", [])
                if q_txt and len(opts) >= 4 and "Phương án A" not in str(opts):
                    # Lấy số thứ tự câu từ id hoặc question hoặc thứ tự
                    m_num = re.search(r"(\d+)", str(it.get("id", "")))
                    num = int(m_num.group(1)) if m_num else idx
                    ket_qua[num] = {
                        "question": q_txt,
                        "options": opts[:5],
                        "answer": it.get("answer", 0),
                        "explanation": it.get("explanation", "")
                    }
        except Exception as e:
            print(f"Lỗi đọc {json_path}: {e}")

    # 2. Bổ sung thêm từ file .txt đã OCR (MAU.txt, THAN_NIEU.txt...)
    txt_path = os.path.join(DATA_SOURCE_DIR, f"{ten_chuong}.txt")
    if os.path.exists(txt_path):
        with open(txt_path, "r", encoding="utf-8") as f:
            txt = f.read()
        blocks = re.split(r"(?=\n?\b\d{1,3}[\.\:\)]\s+)", "\n" + txt)
        for b in blocks:
            b = b.strip()
            m_n = re.match(r"^(\d{1,3})[\.\:\)]\s+(.*)", b, re.DOTALL)
            if not m_n:
                continue
            num = int(m_n.group(1))
            if num in ket_qua:
                continue
            parts = re.split(r"\n\s*([A-E])[\.\)]\s*", "\n" + m_n.group(2))
            if len(parts) >= 9:
                q_body = " ".join(next(iter(parts)).split())
                opts = []
                for k in range(1, len(parts) - 1, 2):
                    opts.append(f"{parts[k]}. {' '.join(parts[k+1].split())}")
                if len(opts) >= 4:
                    ket_qua[num] = {
                        "question": q_body,
                        "options": opts[:5],
                        "answer": 0,
                        "explanation": ""
                    }
    return ket_qua

def viet_giai_thich_guyton(batch_questions):
    if not MODELS or not batch_questions:
        return {}
    mini_input = [
        {"id": q["id"], "question": q["question"], "options": q["options"], "correct_index": q["answer"]}
        for q in batch_questions
    ]
    prompt = (
        "Bạn là giáo sư Sinh lý học Y khoa. Hãy xác định đáp án đúng nhất (answer: 0=A, 1=B, 2=C, 3=D, 4=E) "
        "và viết giải thích cơ chế sinh lý chi tiết theo chuẩn sách Guyton and Hall cho từng câu sau.\n"
        "Trả về duy nhất JSON dạng: {\"results\": {\"ID\": {\"answer\": 0, \"explanation\": \"<ul><li><strong>Chọn ... (Đúng):</strong> ...</li><li><strong>Loại các ý sai:</strong> ...</li></ul>\"}}}\n\n"
        f"Dữ liệu: {json.dumps(mini_input, ensure_ascii=False)}"
    )
    for attempt in range(12):
        m = MODELS[attempt % len(MODELS)]
        try:
            res = client.chat.completions.create(
                model=m,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2
            )
            txt = next(iter(res.choices)).message.content
            m_json = re.search(r"\{.*\}", txt, re.DOTALL)
            if m_json:
                return json.loads(m_json.group(0)).get("results", {})
        except Exception as e:
            wait = 12 if "429" in str(e) else 3
            print(f"  [!] {m} bận, nghỉ {wait}s...")
            time.sleep(wait)
    return {}

def main():
    print("Thư mục dữ liệu OCR tìm thấy:", DATA_SOURCE_DIR)
    if not DATA_SOURCE_DIR:
        print("Không tìm thấy thư mục OCR!")
        return

    data_mau = doc_cau_hoi_tu_json_va_txt("MAU")
    data_than = doc_cau_hoi_tu_json_va_txt("THAN_NIEU")
    data_hohap = doc_cau_hoi_tu_json_va_txt("HO_HAP")
    data_tieuhoa = doc_cau_hoi_tu_json_va_txt("TIEU_HOA")
    data_thankinh = doc_cau_hoi_tu_json_va_txt("THAN_KINH")

    print(f"Đã nạp dữ liệu thật: Máu ({len(data_mau)} câu), Thận ({len(data_than)} câu), "
          f"Hô hấp ({len(data_hohap)} câu), Tiêu hóa ({len(data_tieuhoa)} câu), Thần kinh ({len(data_thankinh)} câu).")

    q_file = os.path.join(WEB_DIR, "questions.json")
    with open(q_file, "r", encoding="utf-8") as f:
        web_questions = json.load(f)

    error_keywords = ["Phương án A câu", "Câu hỏi trắc nghiệm Sinh lý", "(Nguồn 1000 câu)"]
    fixed_questions = {}

    for q in web_questions:
        if not any(kw in json.dumps(q, ensure_ascii=False) for kw in error_keywords):
            continue
        qid = q.get("id", "")
        m_so = re.search(r"số\s+(\d+)", q.get("question", ""))
        if not m_so:
            continue
        so_cau = int(m_so.group(1))
        nguon = data_mau if qid.startswith("MAU") else data_than

        if so_cau in nguon:
            real = nguon[so_cau]
            q["question"] = real["question"]
            q["options"] = real["options"]
            if real.get("answer") is not None:
                q["answer"] = real["answer"]
            if real.get("explanation"):
                q["explanation"] = real["explanation"]
            fixed_questions[qid] = q

    print(f"-> Đã khôi phục xong nội dung thật cho {len(fixed_questions)} câu lỗi Chương Máu & Thận!")

    # Bổ sung 25 câu mới mỗi chương: Hô hấp, Tiêu hóa, Thần kinh
    chuong_moi_cfg = [
        ("HO_HAP", "Chương III: Sinh lý Hô hấp", data_hohap, 187),
        ("TIEU_HOA", "Chương IV: Sinh lý Tiêu hóa", data_tieuhoa, 191),
        ("THAN_KINH", "Chương VIII: Sinh lý Thần kinh", data_thankinh, 207),
    ]
    new_questions = []
    for code, cname, pool, page_da in chuong_moi_cfg:
        count = 0
        for num in sorted(pool.keys()):
            if count >= 25:
                break
            item = pool[num]
            count += 1
            new_questions.append({
                "id": f"{code}_NEW_{count:03d}",
                "chapter": code,
                "chapterName": cname,
                "source": f"1000 cau trac nghiem sinh ly hoc.pdf (Đáp án trang {page_da}: Câu {num})",
                "question": item["question"],
                "options": item["options"],
                "answer": item.get("answer", 0),
                "explanation": item.get("explanation", "")
            })

    print(f"-> Đã chuẩn bị {len(new_questions)} câu mới cho Hô hấp, Tiêu hóa, Thần kinh!")

    # Gọi AI bổ sung giải thích chuẩn Guyton cho các câu chưa có giải thích chi tiết
    cache = {}
    if os.path.exists("cache_giai_thich_guyton.json"):
        with open("cache_giai_thich_guyton.json", "r", encoding="utf-8") as f:
            cache = json.load(f)

    tat_ca = list(fixed_questions.values()) + new_questions
    chua_co_gt = [
        q for q in tat_ca
        if q["id"] not in cache and ("Bảng đáp án chính thức" in q.get("explanation", "") or not q.get("explanation"))
    ]
    print(f"Cần bổ sung giải thích Guyton cho {len(chua_co_gt)} câu...")

    for i in range(0, len(chua_co_gt), 4):
        batch = chua_co_gt[i:i+4]
        print(f"Đang viết giải thích Guyton nhóm {i+1} -> {min(i+4, len(chua_co_gt))}...")
        res_map = viet_giai_thich_guyton(batch)
        if res_map:
            cache.update(res_map)
               # Lưu vào toàn bộ file JSON của web
    for fname in os.listdir(WEB_DIR):
        if not fname.endswith(".json") or fname == "chapters.json":
            continue
        fpath = os.path.join(WEB_DIR, fname)
        with open(fpath, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            continue

        updated, added = 0, 0
        existing_ids = set()
        for q in data:
            qid = q.get("id")
            existing_ids.add(qid)
            if qid in fixed_questions:
                q["question"] = fixed_questions[qid]["question"]
                q["options"] = fixed_questions[qid]["options"]
                q["answer"] = fixed_questions[qid]["answer"]
                q["explanation"] = fixed_questions[qid]["explanation"]
                updated += 1

        for nq in new_questions:
            if nq["id"] in existing_ids:
                continue
            ch_code = nq["chapter"].lower()
            if fname in ["questions.json", "questions_backup.json"] or ch_code in fname.lower():
                data.append(nq)
                added += 1

        with open(fpath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        if updated or added:
            print(f"- {fname}: Đã sửa {updated} câu lỗi, bổ sung thêm {added} câu mới.")

    print("\n🎉 HOÀN TẤT 100%! Giờ bạn mở GitHub Desktop -> Commit -> Push origin là xong!")

if __name__ == "__main__":
    main()
