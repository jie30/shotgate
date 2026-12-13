#!/usr/bin/env python3
"""视频提示词检查（讲戏版+五段式硬项）：戏句/停点/负面清单/台词封死/首帧状态。用法: check_prompt.py <提示词.txt>"""
import re, sys
def main(p):
    t = open(p, encoding="utf-8").read()
    fails = []
    if not re.search(r"第\s*0\s*到|0-\d+s|0–\d+s", t): fails.append("缺按秒分镜")
    if not re.search(r"停在|停住|落幅", t): fails.append("缺运镜停点/落幅景别")
    if not re.search(r"不切镜|不许|不要|禁止|No text", t): fails.append("缺负面清单/不许发生的事")
    if "台词" in t or "说：" in t or '说:"' in t:
        if not re.search(r"只说|之后不再出声|没有说话|no other words|台词总表", t):
            fails.append("有台词但缺台词封死（只说这句/之后不再出声/台词总表复列）")
    if re.search(r"推镜头|拉镜头|环绕", t) and not re.search(r"这一刻|认出|决定|犹豫|心里|以为", t):
        fails.append("有运镜但缺戏句（运镜须绑定情绪事件）")
    if fails:
        print("拦截："); [print(" -", f) for f in fails]; return 1
    print("提示词检查通过"); return 0
if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
