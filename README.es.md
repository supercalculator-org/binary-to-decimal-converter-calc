[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | **Español**

# 0 frente a 671.036.344.478.203.900: un mismo desarrollo posicional, cuatro escenarios normativos y 17 órdenes de magnitud

[![Domain](https://img.shields.io/badge/domain-Conversion-%26-Numeration-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CV-05-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Cite o descargue este repositorio mediante los tres DOI registrados arriba.

**El caso chino devuelve 0 porque la cadena binaria contiene dígitos ilegales; el octal estadounidense da 1,76×10^13, el decimal europeo 7×10^14 y el hexadecimal internacional 6,71×10^17.**

| Campo | Valor |
| --- | --- |
| Tipo de contenido | `data_trend_report` (trend) |
| Dominio | Conversion & Numeration / 单位与进制换算 (`CV`) |
| Subcategoría | Numeral Systems & Encoding / 进制与编码 (`CV-05`) |
| Calculadoras relacionadas | 2 |
| ID del artículo | `TRD-01323` |
| Licencia | MIT © TRANSCEND DATA LLC |

## Conclusiones clave

> La misma rutina de desarrollo posicional, cuatro conjuntos de parámetros extremos: 0, 17.592.186.044.416, 700.000.000.000.000 y 671.036.344.478.203.900. La brecha la explican source_base y la legalidad de los dígitos, no una diferencia de fórmula normativa.

### Preguntas respondidas en el informe completo

- **¿Por qué el caso chino devuelve 0?**
- **¿De dónde sale 17.592.186.044.416?**
- **¿Por qué el caso internacional es el mayor?**
- **¿Estos resultados representan diferencias normativas?**

## Matriz de fórmulas y parámetros

### Entradas

| Calculadora | Clave de entrada | Tipo | Valor por defecto | Unidad | Unidades permitidas |
| --- | --- | --- | ---: | --- | --- |
| `cv-05-011--cv-1525` | `binary_digits` | number | 101101 | empty | empty |
| `cv-05-011--cv-1525` | `source_base` | select | 2 | empty | empty |
| `cv-05-011--cv-1525` | `bit_width` | number | 8 | bit | bit |
| `cv-05-011--cv-1525` | `signed_mode` | select | unsigned | empty | empty |
| `cv-05-036--cv-1550` | `codepoint` | number | 20013 | empty | empty |
| `cv-05-036--cv-1550` | `char_count` | number | 1 | empty | empty |
| `cv-05-036--cv-1550` | `encoding` | select | utf8 | empty | empty |
| `cv-05-036--cv-1550` | `checksum_algo` | select | crc32 | empty | empty |

### Salidas

| Calculadora | Clave de salida | Unidad | Precisión | Salida principal |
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

### Fórmulas principales (extraídas de los pasos en src/)

| Calculadora | Fórmula |
| --- | --- |
| `cv-05-011--cv-1525` | — |
| `cv-05-036--cv-1550` | — |

## Calculadoras relacionadas

Cada calculadora inferior es una implementación real sin dependencias externas en `src/`.

- **[Convertidor binario a decimal — Expansión posicional](https://www.supercalculator.top/es/calc/cv-05-011--cv-1525)** — `CV-1525` / `cv-05-011--cv-1525`
  - Entradas: binary_digits (empty), source_base (empty), bit_width (bit), signed_mode (empty)
  - Salidas: decimal_value (empty), bit_count (bit), weighted_sum (empty), max_unsigned (empty), utilization_ratio (%), signed_decimal (empty)
  - Referencia normativa: `AUTH-CV-SI` · Código fuente: `src/cv-05-011--cv-1525.js`, `src/cv-05-011--cv-1525.py`
- **[Calculadora de bytes UTF-8 y suma de verificación](https://www.supercalculator.top/es/calc/cv-05-036--cv-1550)** — `CV-1550` / `cv-05-036--cv-1550`
  - Entradas: codepoint (empty), char_count (empty), encoding (empty), checksum_algo (empty)
  - Salidas: utf8_bytes_per_char (byte), total_utf8_bytes (byte), checksum_value (checksum), byte_checksum_product (byte·checksum), checksum_density (checksum/byte), encoded_length (byte)
  - Referencia normativa: `AUTH-CV-SI` · Código fuente: `src/cv-05-036--cv-1550.js`, `src/cv-05-036--cv-1550.py`

## Estructura del repositorio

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

## Informe completo

- Informe completo (informe de comparación de datos): [https://www.supercalculator.top/es/insights/numeral-systems-encoding-standard-cross-case-11](https://www.supercalculator.top/es/insights/numeral-systems-encoding-standard-cross-case-11)

## Ejecución rápida

```bash
# Ejecutar todas las calculadoras con sus sample_cases
node src/run_all.js

# Una calculadora (Node, CommonJS)
node -e 'const {calculate}=require("./src/cv-05-011--cv-1525.js"); console.log(calculate({"binary_digits":101101,"source_base":"2","bit_width":8,"signed_mode":"unsigned"}, {"binary_digits":"empty","source_base":"empty","bit_width":"bit","signed_mode":"empty"}));'

# Una calculadora (Python)
python -c "import runpy; m=runpy.run_path('src/cv-05-011--cv-1525.py'); print(m['calculate']({'binary_digits': 101101, 'source_base': '2', 'bit_width': 8, 'signed_mode': 'unsigned'}, {'binary_digits': 'empty', 'source_base': 'empty', 'bit_width': 'bit', 'signed_mode': 'empty'}))"
```

## Cita y DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licencia

MIT © TRANSCEND DATA LLC. Véase LICENSE.
