---
name: cbeta
description: CBETA Q&A over the Buddhist canon with cited sources. Questions
  in any language; answers ZH/EN bilingual.
---

# cbeta — 佛經問答 (CBETA Online RAG)

> Wrapper only. Texts © CBETA Foundation and original authors per `title`+`byline`.
> See NOTICE.md and https://cbeta.org/copyright. Code MIT.

## Purpose
Ask in any language (Chinese best recall, English verified — 2026-11-28 live test:
`"What is emptiness?" -e` → English answer; `ja` lang falls back to Chinese);
the skill queries CBETA Online's RAG pipeline
(retrieve sutra passages → LLM generates answer) and returns the answer
as plain text with cited sources. No login, no API key needed.
Answer language: default zh-tw, `-e` / `--lang en` switches to English.
提問不限語言；回答中/英雙語（預設繁中，`-e` 切英文）。

## How it works (reverse-engineered 2026-11-21, verified live 2026-11-28)
1. `GET https://cbss.dila.edu.tw/rag/retrieve/?q=<urlencoded>&stream=0&cache=0&rows=20&start=0`
   → JSON `{q, results: [{chunk_id, text, title, category, byline, vector_similarity, ...}]}`.
   Use `stream=0` for clean JSON (browser uses `stream=1` SSE+base64 — same data).
2. `POST https://cbetaonline.dila.edu.tw/cbss/llmStream.php`
   JSON body `{"query": q, "chunks": [{"id","text","score"}], "lang": "<zh-tw|en>"}`
   (`lang` controls answer language only — verified `en` returns English even for a Chinese query;
   `ja` falls back to Chinese, so answers are ZH/EN only.)
   → single-line SSE: `data: {...}data: {...}...` (NO newlines).
   Assemble in order: `t=="text"` → append `data`; `t=="start"` tag `a`
   with `attrs.href="#<chunk_id>"` → citation marker.
   Tail tokens are follow-up question suggestions.

## Layout
```
cbeta/
  SKILL.md
  README.md (bilingual 中/英)
  NOTICE.md (CBETA attribution)
  LICENSE (MIT for wrapper code only)
  scripts/cbeta.py        # CLI: cbeta.py "問題" [--rows 20] [--json] [-u] [-e]
```

## Usage
```bash
python3 scripts/cbeta.py "財產損失如何面對?"          # 預設: 無連結
python3 scripts/cbeta.py "如何對治瞋恨?" -u           # 附原站問答+出處連結
python3 scripts/cbeta.py "什麼是空性?" --json          # 結構化 (連結需另加 -u)
python3 scripts/cbeta.py "為什麼於法不說斷滅相?" -e     # 問中文回英文
python3 scripts/cbeta.py "What is emptiness?" -e -u     # 問英文回英文+連結
```

## Notes
- Plain `urllib`, no extra deps. Timeout 120s on the LLM step (streaming LLM).
- `rows` default 20 (same as site). Fewer rows = faster, slightly thinner answers.
- Keep the retrieve query in the source language (Chinese gives best recall); switch only the LLM `lang` for an English answer — do NOT translate the query or append "answer in English" to it.
- Sources: chunk `title` (經名) + `byline` (作者, © original author); citation markers in text are `r`
  (site renders them as reference links).
- If `llmStream.php` ever 4xx/5xx: the retrieve step alone still gives ranked
  sutra passages — degrade gracefully to sources-only output.
- Copyright: all texts © CBETA Foundation + original authors. Respect CBETA usage policy, no bulk scraping.
