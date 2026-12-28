[English](README.md) | [简体中文](README.zh-CN.md) | **繁體中文** | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0 與 671,036,344,478,203,900 同框：4 組進位制工況把「按權展開」拉出 17 個數量級

[![Domain](https://img.shields.io/badge/domain-Conversion-%26-Numeration-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CV-05-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可透過上方三個已註冊 DOI 引用或下載本儲存庫。

**中國 GB/行標工況因二進位制位串含非法數字歸零；美國八進位制口徑 1.76×10^13，歐盟十進位制口徑 7×10^14，國際十六進位制口徑 6.71×10^17。**

| 項目 | 值 |
| --- | --- |
| 內容類型 | `data_trend_report` (trend) |
| 所屬領域 | Conversion & Numeration / 单位与进制换算 (`CV`) |
| 二級子類 | Numeral Systems & Encoding / 进制与编码 (`CV-05`) |
| 關聯算子 | 2 |
| 文章 ID | `TRD-01323` |
| 授權條款 | MIT © TRANSCEND DATA LLC |

## 核心結論

> 同一套「二進位制→十進位制 · 按權展開」演算法，在 4 組極端邊界引數下輸出 0、17,592,186,044,416、700,000,000,000,000、671,036,344,478,203,900。差異主因是 source_base 與位串合法性，不是國家標準公式不同。

### 完整報告中的高頻問題

- **為什麼中國 GB/行標工況的結果是 0？**
- **美國 ASME/ASTM 工況的 17,592,186,044,416 是怎麼算出來的？**
- **國際通用口徑為什麼最大？**
- **這些結果能直接代表不同國家標準的差異嗎？**

## 公式與參數對照表

### 輸入參數

| 算子 | 入參鍵 | 類型 | 預設值 | 單位 | 允許單位 |
| --- | --- | --- | ---: | --- | --- |
| `cv-05-011--cv-1525` | `binary_digits` | number | 101101 | empty | empty |
| `cv-05-011--cv-1525` | `source_base` | select | 2 | empty | empty |
| `cv-05-011--cv-1525` | `bit_width` | number | 8 | bit | bit |
| `cv-05-011--cv-1525` | `signed_mode` | select | unsigned | empty | empty |
| `cv-05-036--cv-1550` | `codepoint` | number | 20013 | empty | empty |
| `cv-05-036--cv-1550` | `char_count` | number | 1 | empty | empty |
| `cv-05-036--cv-1550` | `encoding` | select | utf8 | empty | empty |
| `cv-05-036--cv-1550` | `checksum_algo` | select | crc32 | empty | empty |

### 輸出結果

| 算子 | 出參鍵 | 單位 | 精度 | 主輸出 |
| --- | --- | --- | ---: | :---: |
| `cv-05-011--cv-1525` | `decimal_value` | empty | 0 | ✓ |
| `cv-05-011--cv-1525` | `bit_count` | bit | 0 |  |
| `cv-05-011--cv-1525` | `weighted_sum` | empty | 0 |  |
| `cv-05-011--cv-1525` | `max_unsigned` | empty | 0 |  |
| `cv-05-011--cv-1525` | `utilization_ratio` | % | 2 |  |
| `cv-05-011--cv-1525` | `signed_decimal` | empty | 0 |  |
| `cv-05-036--cv-1550` | `utf8_bytes_per_char` | byte | 0 |  |
| `cv-05-036--cv-1550` | `total_utf8_bytes` | byte | 0 |  |
| `cv-05-036--cv-1550` | `checksum_value` | checksum | 0 |  |
| `cv-05-036--cv-1550` | `byte_checksum_product` | byte·checksum | 0 | ✓ |
| `cv-05-036--cv-1550` | `checksum_density` | checksum/byte | 6 |  |
| `cv-05-036--cv-1550` | `encoded_length` | byte | 0 |  |

### 核心公式（摘自 src/ 分步計算）

| 算子 | 公式 |
| --- | --- |
| `cv-05-011--cv-1525` | — |
| `cv-05-036--cv-1550` | — |

## 關聯算子清單

下列算子均在 `src/` 中提供真實、零外部依賴的實作。

- **[二進位制→十進位制 · 按權展開線上計算器](https://www.supercalculator.top/zh-tw/calc/cv-05-011--cv-1525)** — `CV-1525` / `cv-05-011--cv-1525`
  - 輸入參數: binary_digits (empty), source_base (empty), bit_width (bit), signed_mode (empty)
  - 輸出結果: decimal_value (empty), bit_count (bit), weighted_sum (empty), max_unsigned (empty), utilization_ratio (%), signed_decimal (empty)
  - 標準依據: `AUTH-CV-SI` · 原始碼: `src/cv-05-011--cv-1525.js`, `src/cv-05-011--cv-1525.py`
- **[UTF-8 位元組 · 校驗和計算器](https://www.supercalculator.top/zh-tw/calc/cv-05-036--cv-1550)** — `CV-1550` / `cv-05-036--cv-1550`
  - 輸入參數: codepoint (empty), char_count (empty), encoding (empty), checksum_algo (empty)
  - 輸出結果: utf8_bytes_per_char (byte), total_utf8_bytes (byte), checksum_value (checksum), byte_checksum_product (byte·checksum), checksum_density (checksum/byte), encoded_length (byte)
  - 標準依據: `AUTH-CV-SI` · 原始碼: `src/cv-05-036--cv-1550.js`, `src/cv-05-036--cv-1550.py`

## 儲存庫結構

```text
0-vs-671-036-344-478-203-900-one-positional-expansion-algorithm-four-standard/
├── README.md · README.zh-CN.md · README.zh-TW.md
├── README.ja.md · README.fr.md · README.es.md
├── insights.md
├── SKILL.md
├── mcp-config.json
├── preview.html
├── package.json
├── LICENSE
├── src/   (one .js + .py per calculator, plus run_all.js)
├── data/  (sample_cases.json, chart_data.json)
└── assets/ (optional cover.webp)
```

## 完整報告

- 完整報告 (資料對比報告): [https://www.supercalculator.top/zh-tw/insights/numeral-systems-encoding-standard-cross-case-11](https://www.supercalculator.top/zh-tw/insights/numeral-systems-encoding-standard-cross-case-11)

## 快速執行

```bash
# 用 sample_cases 串聯執行全部算子
node src/run_all.js

# 單一算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/cv-05-011--cv-1525.js"); console.log(calculate({"binary_digits":101101,"source_base":"2","bit_width":8,"signed_mode":"unsigned"}, {"binary_digits":"empty","source_base":"empty","bit_width":"bit","signed_mode":"empty"}));'

# 單一算子（Python）
python -c "import runpy; m=runpy.run_path('src/cv-05-011--cv-1525.py'); print(m['calculate']({'binary_digits': 101101, 'source_base': '2', 'bit_width': 8, 'signed_mode': 'unsigned'}, {'binary_digits': 'empty', 'source_base': 'empty', 'bit_width': 'bit', 'signed_mode': 'empty'}))"
```

## 引用與 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 授權條款

MIT © TRANSCEND DATA LLC. 詳見 LICENSE。
