# cbeta — 以自然語言問佛經 Ask the Buddhist Canon in Natural Language

---

# 中文

## 簡介

**cbeta** 是一個輕量 CLI 加 Agent Skill，讓你以自然語言提問，取得有出處引用的佛經問答。

串接 **CBETA Online 語意搜尋 RAG**（`cbss.dila.edu.tw` 與 `cbetaonline.dila.edu.tw`），免登入，免 API key，只用 Python 標準函式庫 `urllib`。

## 問答語言

提問以自然語言為主，不限語言。中文召回效果最佳，英文已經實測可用，其他語言經由向量檢索亦可提問。

回答提供中英雙語。預設為繁體中文，使用 `-e` 或 `--lang en` 切換為英文。已經實測確認中文提問可以回英文，日文參數目前會退回中文，因此回答僅限中英兩種。

## 用法

```bash
python3 scripts/cbeta.py "財產損失如何面對?"
python3 scripts/cbeta.py "如何對治瞋恨?" -u
python3 scripts/cbeta.py "什麼是空性?" --json
python3 scripts/cbeta.py "為什麼於法不說斷滅相?" -e
python3 scripts/cbeta.py "What is emptiness?" -e -u
```

參數說明：預設為繁中回答且不附連結。`-u` 附上原站問答與出處連結。`--json` 輸出結構化結果。`-e` 為英文回答。

## 安裝與需求

需要 Python 3.9 以上，無第三方依賴。

## 資料來源與版權

本專案僅為介接程式，不含任何經文。所有經文、註釋、語意搜尋結果與問答內容，其版權歸中華電子佛典協會與各筆資料所標示之原著作者所有，以每次回傳之書名與作者欄為準。

官方版權說明請見 CBETA 版權宣告頁與 CBETA Online 站內公告。本 repo 的程式碼以 MIT 授權釋出，不涵蓋 CBETA 回傳之經文內容。使用請遵守 CBETA 站方使用規範，避免大量爬取，預設二十筆已經足夠。

## 官方 API 參考

本專案使用的是 CBETA Online 語意搜尋前端的問答介面。官方另有正統經文 API，適合穩定查詢與大量經文處理：

- DILA-edu 官方 CBETA API：https://github.com/DILA-edu/cbeta-api
- 線上文件：https://cbdata.dila.edu.tw/stable
- 官方技術文件：https://github.com/DILA-edu/cbeta-documentation

定位區分：要查正統經文與穩定介面，用官方 API。要以自然語言直接問答並取得引用出處，用本專案。

## 專案結構

```
cbeta/
├── SKILL.md
├── README.md
├── NOTICE.md
├── LICENSE
├── pyproject.toml
└── scripts/cbeta.py
```

## 授權

程式碼為 MIT，經文與答案為 CBETA 基金會與原作者所有，詳見 NOTICE.md 與 LICENSE。

---

# English

## Overview

**cbeta** is a lightweight CLI and agent skill for asking the Buddhist canon in natural language, with cited sources in every answer.

It connects to the **CBETA Online semantic search RAG** (`cbss.dila.edu.tw` and `cbetaonline.dila.edu.tw`). No login and no API key are required. Only the Python standard library is used.

## Language Support

Questions accept natural language without a language restriction. Chinese gives the best recall. English is verified. Other languages also pass through the same vector retriever.

Answers are bilingual in Chinese and English. The default is Traditional Chinese. Use `-e` or `--lang en` for English. A Japanese language parameter currently falls back to Chinese, so answers are limited to Chinese and English.

## Usage

```bash
python3 scripts/cbeta.py "What is emptiness?" -e -u
python3 scripts/cbeta.py "財產損失如何面對?"
```

The default answer is Traditional Chinese without links. Use `-u` to include source links. Use `--json` for structured output. Use `-e` for an English answer.

## Requirements

Python 3.9 or later is required. No third-party dependencies are needed.

## Data Source and Copyright

This project is only a wrapper and ships no canon text. All sutra texts, commentaries, semantic search results, and answers belong to the Chinese Buddhist Electronic Text Association and the original authors shown in each returned title and byline field.

For official terms, see the CBETA copyright page and CBETA Online notices. Code in this repository is MIT licensed. The MIT license does not cover content returned by CBETA. Please respect the CBETA usage policy and avoid bulk scraping. The default of twenty results is enough.

## Official API Reference

This project uses the CBETA Online semantic search question interface. The official canonical text API is suitable for stable queries and bulk processing:

- Official CBETA API by DILA-edu: https://github.com/DILA-edu/cbeta-api
- Online documentation: https://cbdata.dila.edu.tw/stable
- Technical documentation: https://github.com/DILA-edu/cbeta-documentation

The distinction is simple. For canonical texts and a stable interface, use the official API. For asking questions in natural language with cited answers, use this project.

## Repository Structure

```
cbeta/
├── SKILL.md
├── README.md
├── NOTICE.md
├── LICENSE
├── pyproject.toml
└── scripts/cbeta.py
```

## License

Code is MIT licensed. Texts and answers belong to the CBETA Foundation and the original authors. See NOTICE.md and LICENSE.
