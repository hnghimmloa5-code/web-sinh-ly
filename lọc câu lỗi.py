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
BASE_DIR = os.path.expanduser("~/.copilot/session-state/5ba9cd5a-3f4f-4c14-8ccb-aebd92e798fd/files")
SOL_DIR = os.path.join(BASE_DIR, "pdf-chapter-solutions")
INP_DIR = os.path.join(BASE_DIR, "pdf-chapter-inputs")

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

def doc_solution_json(ten_file):
    path = os.path.join(SOL_DIR, ten_file)
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)
    data = raw if isinstance(raw, list) else raw.get("questions", raw.get("items", []))
    res = []
    for it in data:
        if not isinstance(it, dict):
            continue
        q_txt = str(it.get("question") or "").strip()
        opts = it.get("options") or []
        if q_txt and isinstance(opts, list) and len(opts) >= 4 and "Phương án A" not in str(opts):
            ans = it.get("answer", 0)
            if isinstance(ans, str):
                ans = {"A": 0, "B": 1, "C": 2, "D": 3, "E": 4}.get(ans.strip().upper(), 0)
            res.append({
                "question": q_txt,
                "options": opts[:5],
                "answer": ans if isinstance(ans, int) else 0,
                "explanation": str(it.get("explanation") or "")
            })
    return res

def boc_tach_tiet_nieu(ten_txt="THAN_NIEU.txt"):
    path = os.path.join(INP_DIR, ten_txt)
    if not os.path.exists(path):
        return {}
    raw = open(path, "r", encoding="utf-8").read()
    parts_split = re.split(r"#{4,}\s*ANSWER", raw, flags=re.IGNORECASE)
    q_part = next(iter(parts_split))
    a_part = parts_split.pop() if len(parts_split) > 1 else ""

    ans_map = {}
    for m in re.finditer(r"\b(\d{1,3})\s*[\.\-\:\)]\s*([A-E])\b", a_part):
        ans_map[int(m.group(1))] = {"A": 0, "B": 1, "C": 2, "D": 3, "E": 4}.get(m.group(2), 0)

    clean_lines = [
        ln.strip() for ln in q_part.splitlines()
        if ln.strip() and not ln.strip().startswith("---") and "YHDP" not in ln and "SINH LÝ HỌC" not in ln
    ]
    blocks = re.split(r"(?=\n?\b\d{1,3}\.\s+)", "\n" + "\n".join(clean_lines))
    parsed = {}
    for b in blocks:
        b = b.strip()
        m_n = re.match(r"^(\d{1,3})\.\s+(.*)", b, re.DOTALL)
        if not m_n:
            continue
        num = int(m_n.group(1))
        seg = re.split(r"\n\s*([A-E])[\.\)]\s*", "\n" + m_n.group(2))
        if len(seg) >= 9:
            q_body = " ".join(next(iter(seg)).split())
            opts = [f"{seg[k]}. {' '.join(seg[k+1].split())}" for k in range(1, len(seg) - 1, 2)]
            if len(opts) >= 4:
                parsed[num] = {
                    "question": q_body,
                    "options": opts[:5],
                    "answer": ans_map.get(num, 0),
                    "explanation": ""
                }
    return parsed

def viet_giai_thich_guyton(batch):
    if not MODELS or not batch:
        return {}
    mini = [{"id": q["id"], "question": q["question"], "options": q["options"], "answer": q["answer"]} for q in batch]
    prompt = (
        "Viết giải thích cơ chế sinh lý y khoa ngắn gọn, sâu sắc theo chuẩn sách Guyton and Hall cho từng câu sau.\n"
        "Trả về duy nhất JSON dạng: {\"exp\": {\"ID\": \"<ul><li><strong>Chọn [A/B/C/D/E] (Đúng):</strong> ...</li><li><strong>Loại các ý sai:</strong> ...</li></ul>\"}}\n\n"
        f"{json.dumps(mini, ensure_ascii=False)}"
    )
    for attempt in range(8):
        m = MODELS[attempt % len(MODELS)]
        try:
            res = client.chat.completions.create(model=m, messages=[{"role": "user", "content": prompt}], temperature=0.2)
            txt = next(iter(res.choices)).message.content
            m_j = re.search(r"\{.*\}", txt, re.DOTALL)
            if m_j:
                return json.loads(m_j.group(0)).get("exp", {})
        except Exception:
            time.sleep(6)
    return {}

def main():
    mau_list = doc_solution_json("MAU.json")
    than_dict = boc_tach_tiet_nieu("THAN_NIEU.txt")
    hohap_list = doc_solution_json("HO_HAP.json")
    tieuhoa_list = doc_solution_json("TIEU_HOA.json")
    thankinh_list = doc_solution_json("THAN_KINH.json")
    if not thankinh_list:
        thankinh_list = list(boc_tach_tiet_nieu("THAN_KINH.txt").values())

    print(f"Đã nạp kho dữ liệu thật: Máu={len(mau_list)}, Thận={len(than_dict)}, Hô hấp={len(hohap_list)}, Tiêu hóa={len(tieuhoa_list)}, Thần kinh={len(thankinh_list)}")

    q_path = os.path.join(WEB_DIR, "questions.json")
    web_qs = json.load(open(q_path, "r", encoding="utf-8"))

    existing_texts = set()
    for q in web_qs:
        q_str = str(q.get("question") or "").strip()
        if q_str and "Phương án A" not in str(q) and "Câu hỏi trắc nghiệm" not in str(q):
            existing_texts.add(q_str[:60])

    mau_pool = [x for x in mau_list if x["question"][:60] not in existing_texts]

    fixed_map = {}
    mau_cursor = 0

    for q in web_qs:
        q_str = str(q.get("question") or "").strip()
        opts = q.get("options") or []
        is_fake = ("Phương án A" in str(q)) or ("Câu hỏi trắc nghiệm Sinh lý" in str(q)) or (not q_str) or (len(opts) < 4)
        if not is_fake:
            continue

        qid = str(q.get("id") or "")
        if qid.startswith("MAU") and mau_cursor < len(mau_pool):
            real = mau_pool[mau_cursor]
            mau_cursor += 1
            q.update(real)
            fixed_map[qid] = q
        elif qid.startswith("TIET_NIEU"):
            m_so = re.search(r"số\s+(\d+)", q_str)
            so_cau = int(m_so.group(1)) if m_so else 0
            if so_cau in than_dict:
                q.update(than_dict.pop(so_cau))
                fixed_map[qid] = q
            elif than_dict:
                k_alt = next(iter(than_dict.keys()))
                q.update(than_dict.pop(k_alt))
                fixed_map[qid] = q

    print(f"-> Đã sửa sạch {len(fixed_map)} câu lỗi & câu rỗng (Máu + Tiết niệu)!")

    new_qs = []
    for code, cname, src_list in [
        ("HO_HAP", "Chương III: Sinh lý Hô hấp", hohap_list),
        ("TIEU_HOA", "Chương IV: Sinh lý Tiêu hóa", tieuhoa_list),
        ("THAN_KINH", "Chương VIII: Sinh lý Thần kinh", thankinh_list),
    ]:
        added_c = 0
        for item in src_list:
            if added_c >= 30:
                break
            if item["question"][:60] in existing_texts:
                continue
            existing_texts.add(item["question"][:60])
            added_c += 1
            new_qs.append({
                "id": f"{code}_GUYTON_{added_c:03d}",
                "chapter": code,
                "chapterName": cname,
                "source": "1000 cau trac nghiem sinh ly hoc.pdf (Chuẩn Guyton)",
                "question": item["question"],
                "options": item["options"],
                "answer": item["answer"],
                "explanation": item["explanation"]
            })

    print(f"-> Đã chuẩn bị {len(new_qs)} câu bổ sung (Hô hấp, Tiêu hóa, Thần kinh)!")

    can_gt = [q for q in list(fixed_map.values()) + new_qs if len(str(q.get("explanation") or "")) < 30]
    print(f"Đang viết giải thích Guyton cho {len(can_gt)} câu chưa có lời giải...")
    for i in range(0, len(can_gt), 5):
        batch = can_gt[i:i+5]
        print(f"  Xử lý giải thích {i+1} -> {min(i+5, len(can_gt))}...")
        gt_map = viet_giai_thich_guyton(batch)
        for item in batch:
            if item["id"] in gt_map:
                item["explanation"] = gt_map[item["id"]]
        time.sleep(2)

    for fname in os.listdir(WEB_DIR):
        if not fname.endswith(".json") or fname == "chapters.json":
            continue
        fpath = os.path.join(WEB_DIR, fname)
        data = json.load(open(fpath, "r", encoding="utf-8"))
        if not isinstance(data, list):
            continue

        u_cnt, a_cnt = 0, 0
        ids_in_file = set()
        for q in data:
            qid = q.get("id")
            ids_in_file.add(qid)
            if qid in fixed_map:
                q.update({k: fixed_map[qid][k] for k in ["question", "options", "answer", "explanation"]})
                u_cnt += 1

        for nq in new_qs:
            if nq["id"] in ids_in_file:
                continue
            if fname in ["questions.json", "questions_backup.json"] or nq["chapter"].lower() in fname.lower():
                data.append(nq)
                a_cnt += 1

        with open(fpath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        if u_cnt or a_cnt:
            print(f"- {fname}: Đã cập nhật {u_cnt} câu sửa, thêm {a_cnt} câu mới.")

    print("\n🎉 HOÀN TẤT 100%! Hãy mở GitHub Desktop -> Commit -> Push origin để cập nhật web!")

if __name__ == "__main__":
    main()
