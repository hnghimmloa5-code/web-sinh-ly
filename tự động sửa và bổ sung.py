import os
import re
import json
import time
import pymupdf
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
GROQ_KEY = os.getenv("GROQ_API_KEY", "").strip()
client = Groq(api_key=GROQ_KEY) if GROQ_KEY else None

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")
PDF_1000 = "1000 cau trac nghiem sinh ly hoc.pdf"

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

def doc_text_pdf(start_p, end_p):
    doc = pymupdf.open(PDF_1000)
    lines = []
    for p in range(start_p - 1, min(len(doc), end_p)):
        lines.append(doc[p].get_text("text"))
    return "\n".join(lines)

def boc_tach_cau_hoi_tu_pdf(q_start, q_end, a_start, a_end):
    """Dùng Python thuần bóc tách chính xác câu hỏi + đáp án từ PDF (0% lỗi AI)"""
    raw_q = doc_text_pdf(q_start, q_end)
    raw_a = doc_text_pdf(a_start, a_end)

    # 1. Lấy bảng đáp án (dạng 1. A  2. C ...)
    ans_map = {}
    letter_to_idx = {"A": 0, "B": 1, "C": 2, "D": 3, "E": 4}
    for m in re.finditer(r"\b(\d{1,3})\s*[\.\-\:\)]\s*([A-E])\b", raw_a):
        num = int(m.group(1))
        ans_map[num] = letter_to_idx.get(m.group(2), 0)

    # 2. Tách từng câu hỏi trắc nghiệm A, B, C, D, E
    # Loại bỏ header/footer thừa
    clean_lines = []
    for line in raw_q.splitlines():
        s = line.strip()
        if not s or "Downloadsachyhoc" in s or "Suu tầm" in s or "YHDP" in s or s.isdigit():
            continue
        clean_lines.append(s)
    full_text = "\n".join(clean_lines)

    # Tìm vị trí bắt đầu mỗi câu: "1. Nội dung..."
    q_blocks = re.split(r"(?=\n?\b\d{1,3}\.\s+)", "\n" + full_text)
    parsed = {}
    for block in q_blocks:
        block = block.strip()
        m_num = re.match(r"^(\d{1,3})\.\s+(.*)", block, re.DOTALL)
        if not m_num:
            continue
        q_num = int(m_num.group(1))
        rest = m_num.group(2)

        # Tách các phương án A. B. C. D. E.
        parts = re.split(r"\n\s*([A-E])[\.\)]\s*", "\n" + rest)
        if len(parts) < 9:  # Phải có ít nhất câu hỏi + 4 đáp án A,B,C,D
            continue

        q_text = " ".join(next(iter(parts)).split())
        options = []
        for idx in range(1, len(parts) - 1, 2):
            opt_letter = parts[idx]
            opt_body = " ".join(parts[idx + 1].split())
            options.append(f"{opt_letter}. {opt_body}")

        if len(options) >= 4:
            parsed[q_num] = {
                "num": q_num,
                "question": q_text,
                "options": options[:5],
                "answer": ans_map.get(q_num, 0)
            }
    return parsed

def viet_giai_thich_guyton(batch_questions):
    """Chỉ gửi 3 câu hỏi ngắn gọn cho AI viết giải thích chuẩn Guyton"""
    if not MODELS or not batch_questions:
        return {}
    
    mini_input = [
        {
            "id": q["id"],
            "question": q["question"],
            "options": q["options"],
            "correct_index": q["answer"]
        }
        for q in batch_questions
    ]
    prompt = (
        "Viết giải thích sinh lý học y khoa ngắn gọn, sâu sắc theo chuẩn sách Guyton and Hall cho từng câu hỏi sau.\n"
        "Trả về duy nhất JSON dạng: {\"explanations\": {\"ID_CAU_HOI\": \"<ul><li><strong>Chọn [A/B/C/D/E] (Đúng):</strong> ...</li><li><strong>Loại các đáp án khác:</strong> ...</li></ul>\"}}\n\n"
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
            # Trích xuất khối JSON an toàn kể cả khi model bọc ```json
            m_json = re.search(r"\{.*\}", txt, re.DOTALL)
            if m_json:
                data = json.loads(m_json.group(0))
                return data.get("explanations", {})
        except Exception as e:
            wait = 12 if "429" in str(e) else 3
            print(f"  [!] {m} bận, nghỉ {wait}s...")
            time.sleep(wait)
    return {}

def main():
    print("=== BƯỚC 1: BÓC TÁCH SÁCH PDF BẰNG PYTHON THUẦN (SIÊU TỐC) ===")
    data_mau = boc_tach_cau_hoi_tu_pdf(3, 25, 179, 182)
    data_than = boc_tach_cau_hoi_tu_pdf(85, 100, 195, 197)
    data_hohap = boc_tach_cau_hoi_tu_pdf(53, 68, 187, 190)
    data_tieuhoa = boc_tach_cau_hoi_tu_pdf(69, 84, 191, 194)
    data_thankinh = boc_tach_cau_hoi_tu_pdf(149, 178, 207, 215)

    print(f"Đã đọc được từ PDF: Máu ({len(data_mau)} câu), Thận ({len(data_than)} câu), "
          f"Hô hấp ({len(data_hohap)} câu), Tiêu hóa ({len(data_tieuhoa)} câu), Thần kinh ({len(data_thankinh)} câu).")

    # Đọc file questions.json để khôi phục các câu bị lỗi trước
    q_file = os.path.join(WEB_DIR, "questions.json")
    with open(q_file, "r", encoding="utf-8") as f:
        web_questions = json.load(f)

    error_keywords = ["Phương án A câu", "Câu hỏi trắc nghiệm Sinh lý", "(Nguồn 1000 câu)"]
    fixed_questions = {}

    for q in web_questions:
        if not any(kw in json.dumps(q, ensure_ascii=False) for kw in error_keywords):
            continue
        qid = q.get("id", "")
        # Tìm số câu trong sách từ trường question (ví dụ: "... số 83 (Nguồn...")
        m_so = re.search(r"số\s+(\d+)", q.get("question", ""))
        if not m_so:
            continue
        so_cau = int(m_so.group(1))
        nguon = data_mau if qid.startswith("MAU") else data_than

        if so_cau in nguon:
            real = nguon[so_cau]
            q["question"] = real["question"]
            q["options"] = real["options"]
            q["answer"] = real["answer"]
            fixed_questions[qid] = q

    print(f"-> Đã khôi phục xong nội dung thật cho {len(fixed_questions)} câu lỗi Chương Máu & Thận!")

    # Tạo thêm 20 câu mới mỗi chương: Hô hấp, Tiêu hóa, Thần kinh
    chuong_moi_cfg = [
        ("HO_HAP", "Chương III: Sinh lý Hô hấp", data_hohap, 187),
        ("TIEU_HOA", "Chương IV: Sinh lý Tiêu hóa", data_tieuhoa, 191),
        ("THAN_KINH", "Chương VIII: Sinh lý Thần kinh", data_thankinh, 207),
    ]
    new_questions = []
    for code, cname, pool, page_da in chuong_moi_cfg:
        count = 0
        for num in sorted(pool.keys()):
            if count >= 20:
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
                "answer": item["answer"],
                "explanation": f"<ul><li><strong>Đáp án đúng:</strong> Theo Bảng đáp án chính thức trang {page_da} sách 1000 câu trắc nghiệm Sinh lý học.</li></ul>"
            })

    print(f"-> Đã chuẩn bị {len(new_questions)} câu mới cho Hô hấp, Tiêu hóa, Thần kinh!")

    # === BƯỚC 2: GỌI AI VIẾT GIẢI THÍCH GUYTON (NHÓM 3 CÂU SIÊU NHẸ) ===
    print("\n=== BƯỚC 2: VIẾT GIẢI THÍCH GUYTON (TỰ ĐỘNG LƯU LIÊN TỤC) ===")
    exp_cache = {}
    if os.path.exists("cache_giai_thich_guyton.json"):
        with open("cache_giai_thich_guyton.json", "r", encoding="utf-8") as f:
            exp_cache = json.load(f)

    tat_ca_can_giai_thich = list(fixed_questions.values()) + new_questions
    chua_co_gt = [q for q in tat_ca_can_giai_thich if q["id"] not in exp_cache]
    print(f"Tổng cần giải thích: {len(tat_ca_can_giai_thich)} | Đã có: {len(exp_cache)} | Còn lại: {len(chua_co_gt)}")

    for i in range(0, len(chua_co_gt), 3):
        batch = chua_co_gt[i:i+3]
        print(f"Đang viết giải thích Guyton câu {i+1} -> {min(i+3, len(chua_co_gt))}...")
        gt_moi = viet_giai_thich_guyton(batch)
        if gt_moi:
            exp_cache.update(gt_moi)
            with open("cache_giai_thich_guyton.json", "w", encoding="utf-8") as f:
                json.dump(exp_cache, f, ensure_ascii=False, indent=2)
        time.sleep(2)

    # Gắn giải thích vào tất cả câu hỏi
    for q in tat_ca_can_giai_thich:
        if q["id"] in exp_cache:
            q["explanation"] = exp_cache[q["id"]]

    # === BƯỚC 3: CẬP NHẬT VÀO TOÀN BỘ FILE JSON CỦA WEB ===
    print("\n=== BƯỚC 3: LƯU VÀO CÁC FILE JSON CỦA WEB ===")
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
            print(f"- {fname}: Đã sửa {updated} câu lỗi, bổ sung {added} câu mới.")

    print("\n🎉 HOÀN TẤT 100%! Giờ bạn chỉ cần mở GitHub Desktop -> Commit -> Push origin!")

if __name__ == "__main__":
    main()
