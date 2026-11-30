import os, re

sim_path = os.path.join("SinhLyWebApp", "SinhLyWebApp", "sim3d.js")
txt = open(sim_path, "r", encoding="utf-8").read()

# Cắt bỏ đoạn bị dán lặp giữa nhánh 8 và thay bằng vòng lặp chuẩn
clean_branch8 = """for (let i = 0; i < 36; i++) {
        const isSpec = i % 3 === 0;
        let x = ((i * 31 + t * (currentPhase === 0 ? 90 : 45)) % 290) - 145;
        let y = isSpec && currentPhase === 1 ? Math.sin(i) * 18 : Math.sin(i * 1.9 + t * 2) * 38;
        let z = Math.cos(i * 2.1) * 38;
        items.push({
          x, y, z,
          r: isSpec ? 13 : 9.5,
          c1: isSpec ? colors.at(2) : colors.at(0),
          c2: isSpec ? colors.at(3) : colors.at(1),
          glow: isSpec && currentPhase === 1
        });
      }
    }

    """

new_txt, cnt = re.subn(
    r"for \(let i = 0; i < 36; i\+\+\) \{[\s\S]*?(?=const projected = items\.map)",
    clean_branch8,
    txt,
    count=1
)

open(sim_path, "w", encoding="utf-8").write(new_txt)
print(f"✅ Da sua xong ({cnt} cho)! Dau '{{' = {new_txt.count('{')}, '}}' = {new_txt.count('}')}")
