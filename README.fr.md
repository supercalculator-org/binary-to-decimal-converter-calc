[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | **Français** | [Español](README.es.md)

# 0 contre 671 036 344 478 203 900 : un même développement positionnel, quatre scénarios normatifs, 17 ordres de grandeur

[![Domain](https://img.shields.io/badge/domain-Conversion-%26-Numeration-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CV-05-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Citez ou téléchargez ce dépôt via les trois DOI enregistrés ci-dessus.

**Le cas chinois renvoie 0 car la chaîne binaire contient des chiffres illégaux ; l’octal américain donne 1,76×10^13, le décimal européen 7×10^14 et l’hexadécimal international 6,71×10^17.**

| Champ | Valeur |
| --- | --- |
| Type de contenu | `data_trend_report` (trend) |
| Domaine | Conversion & Numeration / 单位与进制换算 (`CV`) |
| Sous-catégorie | Numeral Systems & Encoding / 进制与编码 (`CV-05`) |
| Calculateurs associés | 2 |
| ID de l’article | `TRD-01323` |
| Licence | MIT © TRANSCEND DATA LLC |

## Points clés

> Même routine de développement positionnel, quatre jeux de paramètres aux limites : 0, 17 592 186 044 416, 700 000 000 000 000 et 671 036 344 478 203 900. L’écart vient de source_base et de la légalité des chiffres, pas d’une différence de formule normative.

### Questions traitées dans le rapport complet

- **Pourquoi le cas chinois renvoie-t-il 0 ?**
- **D’où vient 17 592 186 044 416 ?**
- **Pourquoi le cas international est-il le plus grand ?**
- **Ces résultats représentent-ils des différences normatives ?**

## Matrice des formules et paramètres

### Entrées

| Calculateur | Clé d’entrée | Type | Valeur par défaut | Unité | Unités autorisées |
| --- | --- | --- | ---: | --- | --- |
| `cv-05-011--cv-1525` | `binary_digits` | number | 101101 | empty | empty |
| `cv-05-011--cv-1525` | `source_base` | select | 2 | empty | empty |
| `cv-05-011--cv-1525` | `bit_width` | number | 8 | bit | bit |
| `cv-05-011--cv-1525` | `signed_mode` | select | unsigned | empty | empty |
| `cv-05-036--cv-1550` | `codepoint` | number | 20013 | empty | empty |
| `cv-05-036--cv-1550` | `char_count` | number | 1 | empty | empty |
| `cv-05-036--cv-1550` | `encoding` | select | utf8 | empty | empty |
| `cv-05-036--cv-1550` | `checksum_algo` | select | crc32 | empty | empty |

### Sorties

| Calculateur | Clé de sortie | Unité | Précision | Sortie principale |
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

### Formules principales (extraites des étapes src/)

| Calculateur | Formule |
| --- | --- |
| `cv-05-011--cv-1525` | — |
| `cv-05-036--cv-1550` | — |

## Calculateurs associés

Chaque calculateur ci-dessous est une implémentation réelle sans dépendance externe dans `src/`.

- **[Convertisseur binaire vers décimal — Développement positionnel](https://www.supercalculator.top/fr/calc/cv-05-011--cv-1525)** — `CV-1525` / `cv-05-011--cv-1525`
  - Entrées: binary_digits (empty), source_base (empty), bit_width (bit), signed_mode (empty)
  - Sorties: decimal_value (empty), bit_count (bit), weighted_sum (empty), max_unsigned (empty), utilization_ratio (%), signed_decimal (empty)
  - Référence normative: `AUTH-CV-SI` · Source: `src/cv-05-011--cv-1525.js`, `src/cv-05-011--cv-1525.py`
- **[Calculateur de bytes UTF-8 et de somme de contrôle](https://www.supercalculator.top/fr/calc/cv-05-036--cv-1550)** — `CV-1550` / `cv-05-036--cv-1550`
  - Entrées: codepoint (empty), char_count (empty), encoding (empty), checksum_algo (empty)
  - Sorties: utf8_bytes_per_char (byte), total_utf8_bytes (byte), checksum_value (checksum), byte_checksum_product (byte·checksum), checksum_density (checksum/byte), encoded_length (byte)
  - Référence normative: `AUTH-CV-SI` · Source: `src/cv-05-036--cv-1550.js`, `src/cv-05-036--cv-1550.py`

## Structure du dépôt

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

## Rapport complet

- Rapport complet (rapport de comparaison de données): [https://www.supercalculator.top/fr/insights/numeral-systems-encoding-standard-cross-case-11](https://www.supercalculator.top/fr/insights/numeral-systems-encoding-standard-cross-case-11)

## Démarrage rapide

```bash
# Exécuter tous les calculateurs avec leurs sample_cases
node src/run_all.js

# Un calculateur (Node, CommonJS)
node -e 'const {calculate}=require("./src/cv-05-011--cv-1525.js"); console.log(calculate({"binary_digits":101101,"source_base":"2","bit_width":8,"signed_mode":"unsigned"}, {"binary_digits":"empty","source_base":"empty","bit_width":"bit","signed_mode":"empty"}));'

# Un calculateur (Python)
python -c "import runpy; m=runpy.run_path('src/cv-05-011--cv-1525.py'); print(m['calculate']({'binary_digits': 101101, 'source_base': '2', 'bit_width': 8, 'signed_mode': 'unsigned'}, {'binary_digits': 'empty', 'source_base': 'empty', 'bit_width': 'bit', 'signed_mode': 'empty'}))"
```

## Citation et DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licence

MIT © TRANSCEND DATA LLC. Voir LICENSE.
