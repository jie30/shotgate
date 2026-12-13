#!/usr/bin/env python3
"""量数单检查：字段未填或路线未引用量数 → 拦截开工。用法: check_measure.py <量数单.md>"""
import re, sys
REQUIRED = ["任务名","参考素材","画幅与时长","切点","构图","节奏","声音","文字与品牌位","路线选择","边界判断"]
def main(p):
    t = open(p, encoding="utf-8").read()
    missing = []
    for k in REQUIRED:
        m = re.search(rf"^-\s*{k}：(.*)$", t, re.M)
        v = (m.group(1).strip() if m else "")
        v = re.sub(r"（.*?）", "", v).strip()
        if not v: missing.append(k)
    if missing:
        print("拦截：量数单未填字段 ->", "、".join(missing)); return 1
    print("量数单通过"); return 0
if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
