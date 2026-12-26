from pathlib import Path
from opencc import OpenCC
from multiprocessing import Pool
import time

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
SRC = ROOT / "中文" / "古登堡"
DST = ROOT / "中文" / "古登堡简体"
DST.mkdir(parents=True, exist_ok=True)

cc = OpenCC("t2s")


def work(p: Path):
    out = DST / p.name
    if out.exists() and out.stat().st_size > 100:
        return 0
    text = p.read_text(encoding="utf-8", errors="ignore")
    out.write_text(cc.convert(text), encoding="utf-8")
    return 1


if __name__ == "__main__":
    files = sorted(SRC.glob("*.txt"))
    t0 = time.time()
    with Pool(8) as pool:
        done = sum(pool.map(work, files, chunksize=4))
    print(f"转换 {done} 部，用时 {time.time()-t0:.0f}s", flush=True)
