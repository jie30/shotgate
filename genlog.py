#!/usr/bin/env python3
"""生成账本：记一行账并数同类失败。用法:
  genlog.py add <账本.md> <段名> <工具类> <结果:过/败> <改了什么>
  genlog.py check <账本.md>   # 同段同类失败>=2 → 报警换类"""
import sys
def add(book, seg, cls, res, note):
    with open(book, "a", encoding="utf-8") as f:
        f.write(f"| {seg} | {cls} | {res} | {note} |\n")
    return check(book)
def check(book):
    fails = {}
    with open(book, encoding="utf-8") as ledger:
        for row in ledger:
            if not row.startswith("|"):
                continue
            # Headers and separators have no failure marker in the result column.
            cells = [cell.strip() for cell in row.strip().strip("|").split("|", 3)]
            if len(cells) >= 3 and cells[2] == "败":
                key = (cells[0], cells[1])
                fails[key] = fails.get(key, 0) + 1
    bad = {k: v for k, v in fails.items() if v >= 2}
    if bad:
        for (seg, cls), n in bad.items():
            print(f"报警：{seg} 用「{cls}」已失败 {n} 次——换类不换参数，写明这一类为什么到顶")
        return 1
    print("账本检查通过"); return 0
if __name__ == "__main__":
    if sys.argv[1] == "add": sys.exit(add(*sys.argv[2:7]))
    sys.exit(check(sys.argv[2]))
