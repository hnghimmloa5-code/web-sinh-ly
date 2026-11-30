import json
import re

"""
Công cụ hỗ trợ nạp nhanh câu hỏi từ văn bản hoặc OCR của 2 file PDF Sinh lý
vào file questions.json của dự án C++ PhysioMaster.
"""

def add_question_to_db(chapter_code, chapter_name, source, question, options, answer_idx, explanation, anim_type=None, anim_title=None):
    with open("questions.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    
    entry = {
        "chapter": chapter_code,
        "chapterName": chapter_name,
        "source": source,
        "question": question,
        "options": options,
        "answer": answer_idx,
        "explanation": explanation
    }
    if anim_type:
        entry["animType"] = anim_type
        entry["animTitle"] = anim_title

    data.append(entry)
    with open("questions.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Đã thêm thành công! Tổng số câu hiện tại: {len(data)}")

if __name__ == "__main__":
    print("Sẵn sàng nạp thêm dữ liệu vào questions.json")
