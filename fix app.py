import os, itertools

WEB_DIR = os.path.join("SinhLyWebApp", "SinhLyWebApp")

def xoa_dong(fpath, line_num):
    lines = open(fpath, "r", encoding="utf-8").readlines()
    target = next(itertools.islice(lines, line_num - 1, line_num), "")
    print(f"Xoa dong {line_num} cua {os.path.basename(fpath)}:", target.strip())
    new_lines = [l for i, l in enumerate(lines, 1) if i != line_num]
    open(fpath, "w", encoding="utf-8").writelines(new_lines)

xoa_dong(os.path.join(WEB_DIR, "sim3d.js"), 295)
xoa_dong(os.path.join(WEB_DIR, "app.js"), 255)
print("✅ Đã xóa sạch cả 2 dòng lỗi!")
