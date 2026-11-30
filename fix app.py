import os, re

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")
app_path = os.path.join(WEB_DIR, "app.js")
txt = open(app_path, "r", encoding="utf-8").read()

# Tìm tên hàm chuyển view dùng trong app.js (ví dụ showView('result') hoặc classList.add('hidden'))
m_view = re.search(r"(showView\(['\"]result['\"]\)|document\.getElementById\(['\"][^'\"]*result[^'\"]*['\"]\)\.classList\.remove\(['\"]hidden['\"]\))", txt)
switch_cmd = m_view.group(1) if m_view else "showView('result')"

# Chèn lệnh chuyển sang màn hình kết quả ngay cuối hàm submit()
target = "  updateWrongBadges();\n}"
replacement = f"""  updateWrongBadges();
  if (typeof showView === 'function') showView('result');
  else {{
    document.querySelectorAll('.view, section[id^="view-"]').forEach(v => v.classList.add('hidden'));
    const resEl = document.getElementById('view-result') || document.getElementById('result-view') || document.getElementById('res-score')?.closest('section, div[id]');
    if (resEl) resEl.classList.remove('hidden');
  }}
}}"""

if target in txt:
    txt = txt.replace(target, replacement, 1)
    open(app_path, "w", encoding="utf-8").write(txt)
    print(f"✅ Đã sửa xong nút 'Hoàn thành ✓' trong app.js! (Tìm thấy lệnh: {switch_cmd})")
else:
    print("⚠️ Không khớp nguyên văn đoạn cuối submit()!")
