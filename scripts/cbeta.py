#!/usr/bin/env python3
"""CBETA Online Buddhist Q&A wrapper.

Wrapper code (c) 2026 VLw, MIT (see LICENSE).
Sutra texts / answers (c) CBETA Foundation and original authors
(see NOTICE.md, https://cbeta.org/copyright) — byline per source.

Ask in any language (Chinese best recall, English verified);
answer ZH (default zh-tw) or EN (-e / --lang en).

Usage:
  cbeta.py "財產損失如何面對?" [--rows 20] [--json]
"""
import argparse
import json
import sys
import urllib.parse
import urllib.request

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/157.0.0.0 Safari/537.36")
RETRIEVE = "https://cbss.dila.edu.tw/rag/retrieve/"
LLM = "https://cbetaonline.dila.edu.tw/cbss/llmStream.php"
REFERER = "https://cbetaonline.dila.edu.tw/cbss/?lang=zh-tw"


def retrieve(question, rows=20):
    qs = urllib.parse.urlencode(
        {"q": question, "stream": 0, "cache": 0, "rows": rows, "start": 0})
    req = urllib.request.Request(
        f"{RETRIEVE}?{qs}",
        headers={"User-Agent": UA, "Referer": "https://cbetaonline.dila.edu.tw/",
                 "Origin": "https://cbetaonline.dila.edu.tw", "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=30) as r:
        d = json.loads(r.read())
    return d.get("q", question), d.get("results", [])


def ask_llm(question, results, lang="zh-tw"):
    chunks = [{"id": r["chunk_id"], "text": r["text"],
               "score": r.get("vector_similarity", 0)} for r in results]
    body = json.dumps(
        {"query": question, "chunks": chunks, "lang": lang}).encode()
    req = urllib.request.Request(
        LLM, data=body,
        headers={"User-Agent": UA, "Referer": REFERER,
                 "Origin": "https://cbetaonline.dila.edu.tw",
                 "Content-Type": "application/json", "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=180) as r:
        raw = r.read().decode("utf-8", errors="replace")
    texts, followups, cites = [], [], []
    tail_text = []
    for p in raw.split("data: ")[1:]:
        try:
            o = json.loads(p.strip())
        except Exception:
            continue
        t = o.get("t")
        if t == "text":
            tail_text.append(o.get("data", ""))
        elif t == "start" and o.get("tag") == "a":
            href = (o.get("attrs") or {}).get("href", "")
            if href.startswith("#"):
                # anchor inner text token already renders the "r" marker
                cites.append(href[1:])
    full = "".join(tail_text)
    # Follow-up suggestions: trailing short lines ending with ?/？
    lines = [l.strip() for l in full.splitlines()]
    while lines and lines[-1].endswith(("?", "？")) and len(lines[-1]) < 30:
        followups.insert(0, lines.pop())
    answer = "\n".join(lines).strip()
    return answer, followups, cites


def main():
    ap = argparse.ArgumentParser(description="CBETA Buddhist Q&A")
    ap.add_argument("question")
    ap.add_argument("--rows", type=int, default=20)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("-u", "--urls", action="store_true",
                        help="附上原站問答連結與出處連結 (default 不附)")
    ap.add_argument("-e", "--en", action="store_true",
                        help="English answer (問中文回英文, default 中文)")
    ap.add_argument("--lang", default="zh-tw",
                        help="LLM answer lang, e.g. en (overridden by -e)")
    a = ap.parse_args()
    lang = "en" if a.en else a.lang
    q, results = retrieve(a.question, a.rows)
    if not results:
        print("CBETA: 找不到相關經文 (retrieve empty)", file=sys.stderr)
        return 1
    answer, followups, cites = ask_llm(q, results, lang)
    by_id = {r["chunk_id"]: r for r in results}
    sources = []
    for c in dict.fromkeys(cites):
        r = by_id.get(c, {})
        sources.append({
            "id": c, "title": r.get("title", ""),
            "byline": r.get("byline", ""),
            "score": round(r.get("vector_similarity", 0), 3),
        })
    qlink = (f"https://cbetaonline.dila.edu.tw/cbss/?lang={lang}&q=" +
             urllib.parse.quote(q)) if a.urls else ""
    if a.urls:
        for s in sources:
            r = by_id.get(s["id"], {})
            w = r.get("v_work", r.get("w_work", ""))
            s["url"] = f"https://cbetaonline.dila.edu.tw/zh/{w}" if w else ""
    else:
        sources = [{"id": s["id"], "title": s["title"],
                    "byline": s["byline"], "score": s["score"]}
                   for s in sources]
    if a.json:
        out = {"query": q, "answer": answer,
               "followups": followups, "sources": sources}
        if a.urls:
            out["query_url"] = qlink
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        print(answer)
        if a.urls:
            print(f"\n【原站問答】\n{qlink}")
        if sources:
            print("\n【出處】")
            for s in sources:
                line = f"· {s['title']} ({s['byline']})"
                if s.get("url"):
                    line += f"\n  {s['url']}"
                print(line)
        if followups:
            print("\n【延伸提問】")
            for f in followups:
                print(f"· {f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
