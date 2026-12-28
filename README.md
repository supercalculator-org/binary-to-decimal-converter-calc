**English** | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0 vs 671,036,344,478,203,900: One Positional-Expansion Algorithm, Four Standard Scenarios, 17 Orders of Magnitude

[![Domain](https://img.shields.io/badge/domain-Conversion-%26-Numeration-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CV-05-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Cite or download this repository using the three registered DOIs above.

**The China GB scenario returns 0 because the binary string contains illegal digits; the US octal case returns 1.76×10^13, the EU decimal case 7×10^14, and the international hex case 6.71×10^17.**

| Field | Value |
| --- | --- |
| Content type | `data_trend_report` (trend) |
| Domain | Conversion & Numeration / 单位与进制换算 (`CV`) |
| Sub-category | Numeral Systems & Encoding / 进制与编码 (`CV-05`) |
| Calculators | 2 |
| Article ID | `TRD-01323` |
| License | MIT © TRANSCEND DATA LLC |

## Key takeaways

> Same positional-expansion routine, four extreme boundary parameter sets: 0, 17,592,186,044,416, 700,000,000,000,000, and 671,036,344,478,203,900. The spread is driven by source_base and digit legality, not by a difference in national standard formulas.

### Questions answered in the full report

- **Why does the China GB scenario return 0?**
- **How is 17,592,186,044,416 produced?**
- **Why is the international case the largest?**
- **Do these results represent national standard differences?**

## Formula & parameter matrix

### Inputs

| Calculator | Input key | Type | Default | Unit | Allowed units |
| --- | --- | --- | ---: | --- | --- |
| `cv-05-011--cv-1525` | `binary_digits` | number | 101101 | empty | empty |
| `cv-05-011--cv-1525` | `source_base` | select | 2 | empty | empty |
| `cv-05-011--cv-1525` | `bit_width` | number | 8 | bit | bit |
| `cv-05-011--cv-1525` | `signed_mode` | select | unsigned | empty | empty |
| `cv-05-036--cv-1550` | `codepoint` | number | 20013 | empty | empty |
| `cv-05-036--cv-1550` | `char_count` | number | 1 | empty | empty |
| `cv-05-036--cv-1550` | `encoding` | select | utf8 | empty | empty |
| `cv-05-036--cv-1550` | `checksum_algo` | select | crc32 | empty | empty |

### Outputs

| Calculator | Output key | Unit | Precision | Primary |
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

### Core formulas (extracted from src/ steps)

| Calculator | Formula |
| --- | --- |
| `cv-05-011--cv-1525` | — |
| `cv-05-036--cv-1550` | — |

## Related calculators

Every calculator below is a real, dependency-free implementation in `src/`.

- **[Binary to Decimal Converter — Positional Weight Expansion](https://www.supercalculator.top/calc/cv-05-011--cv-1525)** — `CV-1525` / `cv-05-011--cv-1525`
  - Inputs: binary_digits (empty), source_base (empty), bit_width (bit), signed_mode (empty)
  - Outputs: decimal_value (empty), bit_count (bit), weighted_sum (empty), max_unsigned (empty), utilization_ratio (%), signed_decimal (empty)
  - Standard ref: `AUTH-CV-SI` · Source: `src/cv-05-011--cv-1525.js`, `src/cv-05-011--cv-1525.py`
- **[UTF-8 Byte & Checksum Calculator](https://www.supercalculator.top/calc/cv-05-036--cv-1550)** — `CV-1550` / `cv-05-036--cv-1550`
  - Inputs: codepoint (empty), char_count (empty), encoding (empty), checksum_algo (empty)
  - Outputs: utf8_bytes_per_char (byte), total_utf8_bytes (byte), checksum_value (checksum), byte_checksum_product (byte·checksum), checksum_density (checksum/byte), encoded_length (byte)
  - Standard ref: `AUTH-CV-SI` · Source: `src/cv-05-036--cv-1550.js`, `src/cv-05-036--cv-1550.py`

## Repository layout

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

## Full report

- Full report (data comparison report): [https://www.supercalculator.top/insights/numeral-systems-encoding-standard-cross-case-11](https://www.supercalculator.top/insights/numeral-systems-encoding-standard-cross-case-11)

## Quick run

```bash
# Run all calculators against their sample_cases
node src/run_all.js

# Single calculator (Node, CommonJS)
node -e 'const {calculate}=require("./src/cv-05-011--cv-1525.js"); console.log(calculate({"binary_digits":101101,"source_base":"2","bit_width":8,"signed_mode":"unsigned"}, {"binary_digits":"empty","source_base":"empty","bit_width":"bit","signed_mode":"empty"}));'

# Single calculator (Python)
python -c "import runpy; m=runpy.run_path('src/cv-05-011--cv-1525.py'); print(m['calculate']({'binary_digits': 101101, 'source_base': '2', 'bit_width': 8, 'signed_mode': 'unsigned'}, {'binary_digits': 'empty', 'source_base': 'empty', 'bit_width': 'bit', 'signed_mode': 'empty'}))"
```

## Citation & DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## License

MIT © TRANSCEND DATA LLC. See LICENSE.
