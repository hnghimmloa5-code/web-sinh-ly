import json
import os

folder = "các json câu hỏi"

for filename in os.listdir(folder):
  if filename.endswith(".json"):
    filepath = os.path.join(folder, filename)
    try:
      with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
        print(f"📄 File: {filename} | Tổng số câu: {len(data)}")
        if len(data) > 0:
          print("   Nội dung câu đầu tiên:", data)
          print("-" * 50)
          break
    except Exception as e:
      print(f"❌ Lỗi đọc file {filename}: {e}")
