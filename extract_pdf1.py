import json
import os
import re
import time
from groq import Groq

INPUT_FOLDER = "các json câu hỏi"
OUTPUT_FOLDER = "json_da_sach"
PROGRESS_FILE = "tien_do_ai.json"

# Dùng 2 model xịn nhất đang hoạt động trên tài khoản của bạn:
GROQ_MODELS = ["openai/gpt-oss-120b", "qwen/qwen3.8-27b", "openai/gpt-oss-20b"]

CHUONG_MAP = [
    ("than_kinh", "chuong_8_sinh_ly_than_kinh.json", "THAN_KINH", "Chương VIII: Sinh lý Thần kinh – Cơ – Giác quan"),
    ("thần kinh", "chuong_8_sinh_ly_than_kinh.json", "THAN_KINH", "Chương VIII: Sinh lý Thần kinh – Cơ – Giác quan"),
    ("mau", "chuong_1_sinh_ly_mau.json", "MAU", "Chương I: Sinh lý Hệ Máu"),
    ("máu", "chuong_1_sinh_ly_mau.json", "MAU", "Chương I: Sinh lý Hệ Máu"),
    ("blood", "chuong_1_sinh_ly_mau.json", "MAU", "Chương I: Sinh lý Hệ Máu"),
    ("tim", "chuong_2_sinh_ly_tim_mach.json", "TIM_MACH", "Chương II: Sinh lý Tim mạch"),
    ("ho_hap", "chuong_3_sinh_ly_ho_hap.json", "HO_HAP", "Chương III: Sinh lý Hô hấp"),
    ("hô hấp", "chuong_3_sinh_ly_ho_hap.json", "HO_HAP", "Chương III: Sinh lý Hô hấp"),
    ("tieu_hoa", "chuong_4_sinh_ly_tieu_hoa.json", "TIEU_HOA", "Chương IV: Sinh lý Tiêu hóa"),
    ("tiêu hóa", "chuong_4_sinh_ly_tieu_hoa.json", "TIEU_HOA", "Chương IV: Sinh lý Tiêu hóa"),
    ("tiet_nieu", "chuong_5_sinh_ly_tiet_nieu.json", "TIET_NIEU", "Chương V: Sinh lý Tiết niệu"),
    ("tiết niệu", "chuong_5_sinh_ly_tiet_nieu.json", "TIET_NIEU", "Chương V: Sinh lý Tiết niệu"),
    ("than", "chuong_5_sinh_ly_tiet_nieu.json", "TIET_NIEU", "Chương V: Sinh lý Tiết niệu"),
    ("renal", "chuong_5_sinh_ly_tiet_nieu.json", "TIET_NIEU", "Chương V: Sinh lý Tiết niệu"),
    ("noi_tiet", "chuong_6_sinh_ly_noi_tiet.json", "NOI_TIET", "Chương VI: Sinh lý Nội tiết"),
    ("nội tiết", "chuong_6_sinh_ly_noi_tiet.json", "NOI_TIET", "Chương VI: Sinh lý Nội tiết"),
    ("sinh_duc", "chuong_7_sinh_ly_sinh_duc.json", "SINH_DUC", "Chương VII: Sinh lý Sinh dục"),
    ("sinh dục", "chuong_7_sinh_ly_sinh_duc.json", "SINH_DUC", "Chương VII: Sinh lý Sinh dục"),
]


def xac_dinh_chuong(fname, item):
  txt = (fname + " " + str(item.get("chapter", "")) + " " + str(item.get("id", ""))).lower()
  for kw, out_f, code, name in CHUONG_MAP:
    if kw in txt:
      return out_f, code, name
  for kw, out_f, code, name in CHUONG_MAP:
    if kw in str(item.get("question", "")).lower():
      return out_f, code, name
  return "chuong_khac.json", "KHAC", "Chương Tổng hợp"


def la_giai_thich_so_sai(exp):
  if not exp:
    return True
  txt = re.sub(r"<[^>]+>", " ", exp).strip().lower()
  if len(txt) < 160 or exp.count("<li>") < 3:
    return True
  bad = ["theo bảng đáp án", "đáp án đúng là", "đều là các chức năng", "sai quy luật", "loại a, b", "loại b, c", "loại a, c", "loại a & d", "loại c & d"]
  return any(b in txt for b in bad)


def chuan_hoa(raw, fname):
  out_f, code, name = xac_dinh_chuong(fname, raw)
  q = re.sub(r"^(Câu\s*\d+[:.]?\s*|\d+[:.]\s*)", "", str(raw.get("question", "")).strip())
  opts = raw.get("options", [])
  if isinstance(opts, dict):
    opts = [str(opts[k]).strip() for k in ["A", "B", "C", "D", "E"] if k in opts and str(opts[k]).strip()]
  else:
    opts = [str(o).strip() for o in opts if str(o).strip()]

  ans = raw.get("answer")
  if ans is None:
    ans = {"A": 0, "B": 1, "C": 2, "D": 3, "E": 4}.get(str(raw.get("correct_answer", "")).strip().upper())

  exp = raw.get("explanation")
  exp_html = exp.strip() if isinstance(exp, str) else ""
  if isinstance(exp, dict):
    lbl = ["A", "B", "C", "D", "E"][ans] if isinstance(ans, int) and 0 <= ans < 5 else "?"
    parts = [f"<li><strong>Chọn {lbl} (Đúng):</strong> {exp['correct_analysis']}</li>"] if exp.get("correct_analysis") else []
    w = exp.get("wrong_options_analysis")
    if isinstance(w, dict):
      parts += [f"<li><strong>Loại {k}:</strong> {v}</li>" for k, v in w.items() if str(v).strip()]
    exp_html = "<ul>" + "".join(parts) + "</ul>" if parts else ""
  elif not exp_html and raw.get("explanation_summary"):
    exp_html = f"<ul><li><strong>Giải thích:</strong> {raw['explanation_summary']}</li></ul>"

  return {"id": "", "chapter": code, "chapterName": name, "source": str(raw.get("source") or "Sinh lý học").strip(), "question": q, "options": opts, "answer": ans, "explanation": exp_html, "_file": out_f}


def goi_groq(ds_thieu):
  client = Groq(api_key=GROQ_API_KEY.strip())
  da_giai = json.load(open(PROGRESS_FILE, encoding="utf-8")) if os.path.exists(PROGRESS_FILE) else {}

  i = 0
  m_idx = 0
  while i < len(ds_thieu):
    batch = ds_thieu[i : i + 6]
    if all(str(i + j) in da_giai for j in range(len(batch))):
      i += 6
      continue

    prompt = (
        'Bạn là Giảng viên Y khoa bộ môn Sinh lý học. Trả về đúng định dạng JSON object: {"ket_qua": [{"index": số_thứ_tự, "answer": 0_đến_4, '
        '"explanation": "<ul><li><strong>Chọn [A-E] (Đúng):</strong> giải thích cơ chế sinh lý chi tiết...</li><li><strong>Loại [A-E]:</strong> giải thích từng ý sai...</li></ul>"}]}\n'
        "Bắt buộc giải thích cơ chế sinh lý chuyên sâu cho TỪNG phương án, tuyệt đối không gộp chung.\n\n"
    )
    for j, it in enumerate(batch):
      prompt += f"Index {i + j}: {it['question']}\n" + "\n".join(f"[{k}] {o}" for k, o in enumerate(it["options"])) + "\n"

    ten_model = GROQ_MODELS[m_idx % len(GROQ_MODELS)]
    print(f"⚡ Groq ({ten_model}) đang giải cụm {i + 1} -> {min(i + 6, len(ds_thieu))}/{len(ds_thieu)}...", flush=True)
    try:
      res = client.chat.completions.create(
          model=ten_model,
          messages=[{"role": "user", "content": prompt}],
          response_format={"type": "json_object"},
          temperature=0.2,
      )
      # ĐÃ SỬA LỖI [0] Ở DÒNG NÀY:
      raw_json = res.choices[0].message.content
      content = json.loads(raw_json)
      items_kq = content if isinstance(content, list) else content.get("ket_qua") or next((v for v in content.values() if isinstance(v, list)), [])
      for kq in items_kq:
        da_giai[str(kq["index"])] = {"answer": kq["answer"], "explanation": kq["explanation"]}

      json.dump(da_giai, open(PROGRESS_FILE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
      print(f"   ✅ Đã lưu xong cụm {i + 1} -> {min(i + 6, len(ds_thieu))}!", flush=True)
      i += 6
      time.sleep(2.5)
    except Exception as e:
      print(f"⚠️ Model {ten_model} lỗi ({str(e)[:90]}...). Đổi sang model tiếp theo sau 3s...", flush=True)
      m_idx += 1
      time.sleep(3)

  for idx, it in enumerate(ds_thieu):
    if str(idx) in da_giai:
      it["answer"], it["explanation"] = da_giai[str(idx)]["answer"], da_giai[str(idx)]["explanation"]
  return ds_thieu


tat_ca = {}
for fn in sorted(os.listdir(INPUT_FOLDER)):
  if not fn.endswith(".json"):
    continue
  data = json.load(open(os.path.join(INPUT_FOLDER, fn), encoding="utf-8"))
  if isinstance(data, dict):
    data = next((v for v in data.values() if isinstance(v, list)), [])
  for raw in data:
    if "Câu hỏi trắc nghiệm Sinh lý CHƯƠNG" in str(raw.get("question", "")):
      continue
    it = chuan_hoa(raw, fn)
    key = re.sub(r"[^\w\s]", "", it["question"].lower()).strip()
    if key and len(it["options"]) >= 2:
      if key not in tat_ca or len(it["explanation"]) > len(tat_ca[key]["explanation"]):
        tat_ca[key] = it

sau = [v for v in tat_ca.values() if isinstance(v["answer"], int) and not la_giai_thich_so_sai(v["explanation"])]
so_sai = [v for v in tat_ca.values() if v not in sau]

print(f"✨ Tổng câu sạch: {len(tat_ca)} | ✅ Cơ chế sâu: {len(sau)} | ⚠️ Giải thích sơ sài: {len(so_sai)}", flush=True)
if input("👉 Gõ 'y' để tiếp tục: ").strip().lower() == "y":
  if so_sai and input(f"🧠 Dùng Groq AI viết lại cơ chế cho {len(so_sai)} câu sơ sài? (y/n): ").strip().lower() == "y":
    so_sai = goi_groq(so_sai)
  gom = {}
  for it in sau + so_sai:
    gom.setdefault(it.pop("_file"), []).append(it)
  os.makedirs(OUTPUT_FOLDER, exist_ok=True)
  for fn, items in sorted(gom.items()):
    for idx, it in enumerate(items, 1):
      it["id"] = f"{it['chapter']}_{idx:03d}"
    json.dump(items, open(os.path.join(OUTPUT_FOLDER, fn), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"✅ {fn}: {len(items)} câu", flush=True)
  print("🎉 HOÀN TẤT 100%!", flush=True)
