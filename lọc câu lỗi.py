import os
import json

# Thư mục chứa các file JSON của trang web
WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")
# File kết quả tổng hợp các câu lỗi
OUTPUT_FILE = "cau_loi_can_sua.json"

# Các từ khóa nhận diện câu hỏi/đáp án giả lập bị lỗi
ERROR_KEYWORDS = [
    "Phương án A câu",
    "Phương án B câu",
    "Phương án C câu",
    "Phương án D câu",
    "Câu hỏi trắc nghiệm Sinh lý",
    "(Nguồn 1000 câu)"
]

def is_error_question(item):
    # Chuyển toàn bộ nội dung của 1 câu hỏi thành chuỗi chữ để kiểm tra
    text_dump = json.dumps(item, ensure_ascii=False)
    for kw in ERROR_KEYWORDS:
        if kw in text_dump:
            return True
    return False

def main():
    if not os.path.exists(WEB_DIR):
        print(f"Không tìm thấy thư mục: {WEB_DIR}")
        return

    error_list = []
    total_checked = 0

    for filename in os.listdir(WEB_DIR):
        if not filename.endswith(".json"):
            continue
        
        filepath = os.path.join(WEB_DIR, filename)
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception as e:
            print(f"Lỗi đọc file {filename}: {e}")
            continue

        # Xử lý trường hợp file JSON là danh sách [...] hoặc object chứa mảng {"questions": [...]}
        questions = data if isinstance(data, list) else data.get("questions", [])
        if not isinstance(questions, list):
            continue

        file_errors = 0
        for idx, q in enumerate(questions):
            total_checked += 1
            if is_error_question(q):
                file_errors += 1
                error_list.append({
                    "file_nguon": filename,
                    "vi_tri_index": idx,
                    "du_lieu_goc": q
                })

        print(f"- {filename}: phát hiện {file_errors}/{len(questions)} câu lỗi")

    # Xuất toàn bộ câu lỗi ra file tổng hợp
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(error_list, f, ensure_ascii=False, indent=2)

    print("\n" + "="*45)
    print(f"HOÀN TẤT! Đã kiểm tra {total_checked} câu.")
    print(f"Tổng số câu lỗi gom được: {len(error_list)} câu.")
    print(f"Đã lưu danh sách cần sửa tại: {os.path.abspath(OUTPUT_FILE)}")

if __name__ == "__main__":
    main()
