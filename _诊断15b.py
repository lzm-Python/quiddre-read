# -*- coding: utf-8 -*-
import re
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")

CHECKS = {
    "3300":  ["INTRODUCTION AND PLAN OF THE WORK", "\nBOOK I", "CHAPTER I"],
    "1228":  ["INTRODUCTION", "AN HISTORICAL SKETCH", "CHAPTER I", "Variation under Domestication"],
    "34901": ["CHAPTER I", "INTRODUCTORY", "ON LIBERTY"],
    "6762":  ["BOOK I", "CHAPTER I", "POLITICS"],
    "15489": ["CHAPTER I", "DREAMS HAVE A MEANING", "PREFACE"],
    "944":   ["CHAPTER I", "PREFACE", "STATION"],
    "46333": ["BOOK I", "THE SOCIAL CONTRACT", "CHAPTER I"],
    "6688":  ["Chapter I. Outside Dorlcote Mill", "Chapter I", "BOOK FIRST"],
    "153":   ["PART I", "AT MARYGREEN", "Part First"],
    "122":   ["BOOK FIRST", "CHAPTER I", "A Face on Which Time"],
    "5658":  ["LORD JIM", "AUTHOR", "CHAPTER 1", "CHAPTER I"],
    "1074":  ["CHAPTER I", "CHAPTER ONE"],
    "541":   ["CHAPTER I", "I."],
}

for gid, keys in CHECKS.items():
    p = ROOT / "英文" / ("%s.txt" % gid)
    t = p.read_text(encoding="utf-8")
    print("=====", gid, "len", len(t))
    for k in keys:
        pos = [m.start() for m in re.finditer(re.escape(k), t)]
        print("   %-34s %s" % (k[:34], pos[:6]))
