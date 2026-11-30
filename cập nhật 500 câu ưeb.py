import json
import os
import shutil

# Đường dẫn thư mục web chứa file questions.json của bạn
web_folder = r"E:\Web sinh lý\SinhLyWebApp\SinhLyWebApp"
target_file = os.path.join(web_folder, "questions.json")

# 1. Sao lưu file questions.json cũ phòng hờ
if os.path.exists(target_file):
  shutil.copy(target_file, os.path.join(web_folder, "questions_backup.json"))

# 2. Gộp toàn bộ 8 file chương sạch thành 1 file questions.json duy nhất
tat_ca_cau = []
for i in range(1, 9):
  for fn in sorted(os.listdir(web_folder)):
    if fn.startswith(f"chuong_{i}_") and fn.endswith(".json"):
      with open(os.path.join(web_folder, fn), "r", encoding="utf-8") as f:
        tat_ca_cau.extend(json.load(f))

with open(target_file, "w", encoding="utf-8") as f:
  json.dump(tat_ca_cau, f, ensure_ascii=False, indent=2)

print(
    f"🎉 XONG! Đã nạp thành công {len(tat_ca_cau)} câu hỏi vào web"
    " (questions.json)!"
)
