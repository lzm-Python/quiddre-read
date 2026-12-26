# -*- coding: utf-8 -*-
"""繁体→简体转换 v3
修正上一版的问题：
1. 私用区字符（显示成方块/乱码的“变形字”）一律剔除
2. 「著」在古籍里多是「着」，只在「著名/著作/土著」这类读 zhù 的词里保留
3. 「徵」→「征」，但「宫商角徵羽」「变徵」保留
4. 「麽」→「么」、「苧」→「苎」等 OpenCC 漏掉的常用字补齐
用法：python 转换简体v3.py 古登堡 殆知阁
"""
import sys, re, time, os
from pathlib import Path
from multiprocessing import Pool
from collections import Counter
import opencc

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
CC = opencc.OpenCC("t2s")

PUA = re.compile(r"[\ue000-\uf8ff]")
# 读 zhù、要保留「著」的词
ZHU = re.compile(r"(著[名作書书者稱称述錄录眼實实落急]|著手|土[著])|([原作專专譯译論论巨名拙新遺遗編编撰])著")
# 「徵」保留 zhǐ 义
ZHI = re.compile(r"[角变變徵]徵|徵羽")
CHAR_FIX = {"麽": "么", "苧": "苎", "昇": "升", "衹": "只", "祇": "只", "牠": "它", "喫": "吃"}


def convert(text: str) -> str:
    text = PUA.sub("", text)
    keep = []

    def hold(m):
        keep.append(m.group())
        return f"\x00{len(keep)-1}\x00"

    text = ZHU.sub(hold, text)
    text = ZHI.sub(hold, text)
    out = CC.convert(text)
    # 「著」剩下的全部按「着」处理
    out = out.replace("著", "着")
    for a, b in CHAR_FIX.items():
        out = out.replace(a, b)
    out = re.sub(r"\x00(\d+)\x00", lambda m: keep[int(m.group(1))], out)
    # 复原后仍可能是繁体，再过一次
    return CC.convert(out)


def work(args):
    src, dst = args
    out = dst / src.name
    if not os.environ.get("FORCE") and out.exists() and out.stat().st_size > 100 \
            and out.stat().st_mtime >= src.stat().st_mtime:
        return 0
    t = src.read_text(encoding="utf-8", errors="ignore")
    out.write_text(convert(t), encoding="utf-8")
    return 1


if __name__ == "__main__":
    names = sys.argv[1:] or ["古登堡"]
    jobs = []
    for n in names:
        s = ROOT / "中文" / n
        d = ROOT / "中文" / (n + "简体")
        d.mkdir(exist_ok=True)
        jobs += [(p, d) for p in sorted(s.glob("*.txt"))]
    t0 = time.time()
    with Pool(8) as pool:
        n = sum(pool.map(work, jobs, chunksize=4))
    print(f"转换 {n} 部 / 共 {len(jobs)} 部，用时 {time.time()-t0:.0f}s", flush=True)

