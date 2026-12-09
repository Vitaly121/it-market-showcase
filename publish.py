#!/usr/bin/env python3
"""Копирует витрину из платформы в этот репозиторий (GitHub Pages) с меткой noindex.

    /usr/bin/python3 publish.py <путь к showcase/index.html> <sha>
Печатает "changed" или "same". Коммит и push делает вызывающий.
"""
import re
import sys
from pathlib import Path

src, sha = Path(sys.argv[1]), sys.argv[2]
dst = Path(__file__).resolve().parent / "index.html"
s = src.read_text(encoding="utf-8")
if 'name="robots"' not in s:
    m = re.search(r"<head[^>]*>", s)
    s = s[:m.end()] + '\n<meta name="robots" content="noindex, nofollow">' + s[m.end():]
old = dst.read_text(encoding="utf-8") if dst.exists() else ""
if old == s:
    print("same")
else:
    dst.write_text(s, encoding="utf-8")
    (dst.parent / "SOURCE").write_text(f"it-market-platform main showcase/index.html sha {sha}\n", encoding="utf-8")
    print("changed")
