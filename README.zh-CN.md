[English](README.md) | **简体中文** | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0 与 671,036,344,478,203,900 同框：4 组进制工况把「按权展开」拉出 17 个数量级

[![Domain](https://img.shields.io/badge/domain-Conversion-%26-Numeration-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CV-05-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可通过上方三个已注册 DOI 引用或下载本仓库。

**中国 GB/行标工况因二进制位串含非法数字归零；美国八进制口径 1.76×10^13，欧盟十进制口径 7×10^14，国际十六进制口径 6.71×10^17。**

| 项目 | 值 |
| --- | --- |
| 内容类型 | `data_trend_report` (trend) |
| 所属领域 | Conversion & Numeration / 单位与进制换算 (`CV`) |
| 二级子类 | Numeral Systems & Encoding / 进制与编码 (`CV-05`) |
| 关联算子 | 2 |
| 文章 ID | `TRD-01323` |
| 许可证 | MIT © TRANSCEND DATA LLC |

## 核心结论

> 同一套「二进制→十进制 · 按权展开」算法，在 4 组极端边界参数下输出 0、17,592,186,044,416、700,000,000,000,000、671,036,344,478,203,900。差异主因是 source_base 与位串合法性，不是国家标准公式不同。

### 完整报告中的高频问题

- **为什么中国 GB/行标工况的结果是 0？**
- **美国 ASME/ASTM 工况的 17,592,186,044,416 是怎么算出来的？**
- **国际通用口径为什么最大？**
- **这些结果能直接代表不同国家标准的差异吗？**

## 公式与参数对照表

### 输入参数

| 算子 | 入参键 | 类型 | 默认值 | 单位 | 允许单位 |
| --- | --- | --- | ---: | --- | --- |
| `cv-05-011--cv-1525` | `binary_digits` | number | 101101 | empty | empty |
| `cv-05-011--cv-1525` | `source_base` | select | 2 | empty | empty |
| `cv-05-011--cv-1525` | `bit_width` | number | 8 | bit | bit |
| `cv-05-011--cv-1525` | `signed_mode` | select | unsigned | empty | empty |
| `cv-05-036--cv-1550` | `codepoint` | number | 20013 | empty | empty |
| `cv-05-036--cv-1550` | `char_count` | number | 1 | empty | empty |
| `cv-05-036--cv-1550` | `encoding` | select | utf8 | empty | empty |
| `cv-05-036--cv-1550` | `checksum_algo` | select | crc32 | empty | empty |

### 输出结果

| 算子 | 出参键 | 单位 | 精度 | 主输出 |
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

### 核心公式（摘自 src/ 分步计算）

| 算子 | 公式 |
| --- | --- |
| `cv-05-011--cv-1525` | — |
| `cv-05-036--cv-1550` | — |

## 关联算子列表

下列算子均在 `src/` 中提供真实、零外部依赖的实现。

- **[二进制→十进制 · 按权展开在线计算器](https://www.supercalculator.top/zh-cn/calc/cv-05-011--cv-1525)** — `CV-1525` / `cv-05-011--cv-1525`
  - 输入参数: binary_digits (empty), source_base (empty), bit_width (bit), signed_mode (empty)
  - 输出结果: decimal_value (empty), bit_count (bit), weighted_sum (empty), max_unsigned (empty), utilization_ratio (%), signed_decimal (empty)
  - 标准依据: `AUTH-CV-SI` · 源码: `src/cv-05-011--cv-1525.js`, `src/cv-05-011--cv-1525.py`
- **[UTF-8 字节 · 校验和计算器](https://www.supercalculator.top/zh-cn/calc/cv-05-036--cv-1550)** — `CV-1550` / `cv-05-036--cv-1550`
  - 输入参数: codepoint (empty), char_count (empty), encoding (empty), checksum_algo (empty)
  - 输出结果: utf8_bytes_per_char (byte), total_utf8_bytes (byte), checksum_value (checksum), byte_checksum_product (byte·checksum), checksum_density (checksum/byte), encoded_length (byte)
  - 标准依据: `AUTH-CV-SI` · 源码: `src/cv-05-036--cv-1550.js`, `src/cv-05-036--cv-1550.py`

## 仓库结构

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

## 完整报告

- 完整报告 (数据对比报告): [https://www.supercalculator.top/zh-cn/insights/numeral-systems-encoding-standard-cross-case-11](https://www.supercalculator.top/zh-cn/insights/numeral-systems-encoding-standard-cross-case-11)

## 快速运行

```bash
# 用 sample_cases 串联运行全部算子
node src/run_all.js

# 单个算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/cv-05-011--cv-1525.js"); console.log(calculate({"binary_digits":101101,"source_base":"2","bit_width":8,"signed_mode":"unsigned"}, {"binary_digits":"empty","source_base":"empty","bit_width":"bit","signed_mode":"empty"}));'

# 单个算子（Python）
python -c "import runpy; m=runpy.run_path('src/cv-05-011--cv-1525.py'); print(m['calculate']({'binary_digits': 101101, 'source_base': '2', 'bit_width': 8, 'signed_mode': 'unsigned'}, {'binary_digits': 'empty', 'source_base': 'empty', 'bit_width': 'bit', 'signed_mode': 'empty'}))"
```

## 引用与 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 许可证

MIT © TRANSCEND DATA LLC. 详见 LICENSE。
