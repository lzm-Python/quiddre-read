# -*- coding: utf-8 -*-
"""从 GitHub 上的殆知阁古籍库（garychowcmu/daizhigev20）抓取中文公版书纯文本
目录分层：集藏/小说、子藏/笔记、诗藏/剧曲……  本脚本按组抓取，UTF-8 输出
"""
import json, os, re, sys, time, hashlib
from pathlib import Path
import requests

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
TREE = Path(os.environ.get("TEMP", ".")) / "dz.json"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
DST = ROOT / "中文" / "殆知阁"
DST.mkdir(parents=True, exist_ok=True)

GROUPS = sys.argv[1:] or ["集藏/小说"]
API = "https://api.github.com/repos/garychowcmu/daizhigev20/contents/{}?ref=master"
S = requests.Session()
S.headers.update({"Authorization": f"Bearer {TOKEN}", "User-Agent": "quiddre-read",
                  "Accept": "application/vnd.github.raw"})

entries = json.loads(TREE.read_text(encoding="utf-8"))
files = [e["path"] for e in entries
         if e["type"] == "blob" and any(e["path"].startswith(g + "/") for g in GROUPS)]
print("待抓", len(files), "部", flush=True)

BAD = re.compile(r'[\\/:*?"<>|]')
def safe(name):
    return BAD.sub("_", name)

ok = 0
skip = 0
fail = 0
done = 0
import threading
from concurrent.futures import ThreadPoolExecutor
LK = threading.Lock()

def one(path):
    global ok, skip, fail, done
    fn = path.split("/")[-1]
    out = DST / safe(fn)
    if out.exists() and out.stat().st_size > 500:
        with LK:
            skip += 1
            done += 1
        return
    for attempt in range(4):
        try:
            r = S.get(API.format(requests.utils.quote(path)), timeout=60)
            if r.status_code == 403:
                time.sleep(5 * (attempt + 1)); continue
            r.raise_for_status()
            t = r.content.decode("utf-8", errors="ignore")
            if t.count("\ufffd") > 20:
                t = r.content.decode("gb18030", errors="ignore")
            t = t.replace("\r\n", "\n").strip()
            if len(t) < 500:
                raise ValueError("太短")
            out.write_text(t, encoding="utf-8")
            with LK:
                ok += 1
            break
        except Exception as e:
            if attempt == 3:
                with LK:
                    fail += 1
                print("FAIL", fn, e, flush=True)
            else:
                time.sleep(2 * (attempt + 1))
    with LK:
        done += 1
        if done % 25 == 0:
            print(f"  {done}/{len(files)} 新{ok} 跳过{skip} 失败{fail}", flush=True)

with ThreadPoolExecutor(max_workers=6) as ex:
    list(ex.map(one, files))

print(f"完成：新增 {ok}，跳过 {skip}，失败 {fail}", flush=True)
