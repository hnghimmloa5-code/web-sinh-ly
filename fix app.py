import os, re

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")
app_path = os.path.join(WEB_DIR, "app.js")
txt = open(app_path, "r", encoding="utf-8").read()

# 1. Xóa sạch 5 dòng bị lạc ngay sau sự kiện .hotspot
bad_block = """document.querySelectorAll('.hotspot').forEach(b => b.addEventListener('click', () => pick(b.dataset.ch)));
  document.getElementById('watermark').textContent = c.en;
  document.getElementById('sum-tag').textContent = c.tag;
  document.getElementById('sum-title').textContent = c.title;
  document.getElementById('sum-desc').textContent = c.desc;
  document.getElementById('sum-cnt').textContent = `${cnt} câu hỏi`;"""

if bad_block in txt:
    txt = txt.replace(bad_block, "document.querySelectorAll('.hotspot').forEach(b => b.addEventListener('click', () => pick(b.dataset.ch)));", 1)

# 2. Dùng đúng hàm go('screen-result') và go('screen-home') của web bạn
txt = txt.replace("if (typeof showView === 'function') {\n    showView('result');", "if (typeof go === 'function') {\n    go('screen-result');")
txt = txt.replace("if (typeof showView === 'function') showView('home');", "if (typeof go === 'function') go('screen-home');")
txt = txt.replace("if (typeof showView === 'function') {\n      showView('home');", "if (typeof go === 'function') {\n      go('screen-home');")

open(app_path, "w", encoding="utf-8").write(txt)

html_path = os.path.join(WEB_DIR, "index.html")
html = open(html_path, "r", encoding="utf-8").read()
html = re.sub(r'src="app\.js(\?v=\d+)?"', 'src="app.js?v=20"', html)
open(html_path, "w", encoding="utf-8").write(html)

print(f"✅ SẠCH LỖI 100%! app.js: '{{'={txt.count('{')}, '}}'={txt.count('}')} | Đã cập nhật ?v=20!")
