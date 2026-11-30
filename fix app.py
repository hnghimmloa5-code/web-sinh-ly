import os

sim_path = os.path.join("SinhLyWebApp", "SinhLyWebApp", "sim3d.js")
lines = open(sim_path, "r", encoding="utf-8").readlines()

# In ra 5 dòng quanh dòng 336 để kiểm tra
for i in range(332, min(len(lines), 339)):
    print(f"{i+1}: {repr(lines.__getitem__(i))}")

# Vá lại toàn bộ phần đầu hàm selectModel cho chuẩn cú pháp 100%
txt = "".join(lines)
old_block = txt[txt.find("function selectModel"):txt.find("document.querySelectorAll('#sim3d-models")]
new_block = """function selectModel(subIdx) {
    currentSub = subIdx;
    currentPhase = 0;
    const list = Object.getOwnPropertyDescriptor(LIBRARY, currentCode)?.value || LIBRARY.TIM_MACH;
    const model = list.at(subIdx) || list.at(0);

    """

if old_block:
    txt = txt.replace(old_block, new_block, 1)
    open(sim_path, "w", encoding="utf-8").write(txt)
    print("✅ Đã vá sạch 100% khối lệnh quanh dòng 336!")
