import os, re

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")
app_path = os.path.join(WEB_DIR, "app.js")
txt = open(app_path, "r", encoding="utf-8").read()

# In ra 15 dòng cuối của app.js quanh dòng 325 để kiểm tra xem còn biến 'c' nào bị lỗi không
lines = txt.splitlines()
for i in range(max(0, 318), min(len(lines), 336)):
    print(f"{i+1}: {lines.__getitem__(i)}")

# Gỡ bỏ các thẻ <link rel="stylesheet"> trỏ tới URL ngoài bị lỗi trong index.html
html_path = os.path.join(WEB_DIR, "index.html")
html = open(html_path, "r", encoding="utf-8").read()
html = re.sub(r'<link[^>]+rel=["\']stylesheet["\'][^>]+href=["\']https?://[^"\']+["\'][^>]*>\s*', '', html)
open(html_path, "w", encoding="utf-8").write(html)
print("✅ Đã dọn sạch link CSS ngoài gây cảnh báo!")
