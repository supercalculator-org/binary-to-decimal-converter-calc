# 0 vs 671,036,344,478,203,900: One Positional-Expansion Algorithm, Four Standard Scenarios, 17 Orders of Magnitude

> [English](#english) | [简体中文](#简体中文) · [https://www.supercalculator.top/insights/numeral-systems-encoding-standard-cross-case-11](https://www.supercalculator.top/insights/numeral-systems-encoding-standard-cross-case-11)

## English

**The China GB scenario returns 0 because the binary string contains illegal digits; the US octal case returns 1.76×10^13, the EU decimal case 7×10^14, and the international hex case 6.71×10^17.**

> **Key takeaway**: Same positional-expansion routine, four extreme boundary parameter sets: 0, 17,592,186,044,416, 700,000,000,000,000, and 671,036,344,478,203,900. The spread is driven by source_base and digit legality, not by a difference in national standard formulas.

## One-line finding

Same positional-expansion routine, four extreme boundary parameter sets: **0**, **17,592,186,044,416**, **700,000,000,000,000**, and **671,036,344,478,203,900**. The spread is not formula drift; it is driven by `source_base`, digit legality, and positional weight.

## Measured data

| Scenario label | source_base | binary_digits | bit_width | decimal_value | Status |
|---|---:|---:|---:|---:|---|
| China GB scenario | 2 | 150000000000000 | 17.065 | 0 | critical |
| US ASME/ASTM scenario | 8 | 400000000000000 | 28.09 | 17,592,186,044,416 | critical |
| EU EN/ISO scenario | 10 | 700000000000000 | 41.32 | 700,000,000,000,000 | critical |
| International | 16 | 950000000000000 | 52.345 | 671,036,344,478,203,900 | critical |

Source: `CV-1525` `calculate(inputs, units)` runs; all four cases triggered threshold index 2 and returned `critical`.

## Why the numbers diverge

1. **China GB scenario = 0**: with `source_base=2`, the string `150000000000000` contains `5`, which is illegal in binary. The calculator applies a boundary guard and returns 0. This is input validation, not a national-standard failure.
2. **US ASME/ASTM scenario = 17,592,186,044,416**: `400000000000000` read as octal equals `4×8^14 = 2^44`, safely inside 64-bit unsigned range.
3. **EU EN/ISO scenario = 700,000,000,000,000**: with `source_base=10`, the string is read as decimal and stays at the same order of magnitude.
4. **International = 671,036,344,478,203,900**: `950000000000000` as hex equals `9×16^14 + 5×16^13`, the largest positional-weight accumulation in the set.

## Rigor note: extreme boundary reference

The `binary_digits` values are on the order of 10^14, and `bit_width` includes fractional values such as 17.065, 28.09, 41.32, and 52.345. These are not normal encoding inputs. They are stress-test boundaries designed to observe behavior under illegal strings, cross-base interpretation, and very large positional weights. **Treat the results as extreme boundary references, not as everyday national-standard conversion outputs.**

## Reproduce it

- Open [Binary to Decimal · Positional Expansion](https://www.supercalculator.top/calc/cv-05-011--cv-1525) and enter the table values;
- Cross-check byte-level encoding with [UTF-8 Bytes · Checksum](https://www.supercalculator.top/calc/cv-05-036--cv-1550);
- For normal use, keep `binary_digits` within 64 bits and set `bit_width` to an integer.

## Bottom line

The headline is not “which country is bigger.” It is **0 and 6.71×10^17 in the same chart**: one illegal binary string can zero the output, while one hex string can push positional weight into the 10^17 range. Validate `source_base` and digit legality before comparing results.

## FAQ

### Why does the China GB scenario return 0?

Because `source_base=2` but the string `150000000000000` contains `5`, an illegal binary digit; the boundary guard returns 0.

### How is 17,592,186,044,416 produced?

`400000000000000` as octal equals `4×8^14 = 2^44 = 17,592,186,044,416`.

### Why is the international case the largest?

Hex `950000000000000` equals `9×16^14 + 5×16^13 = 671,036,344,478,203,900`, the highest positional-weight accumulation.

### Do these results represent national standard differences?

No. The labels are scenario labels and the parameters are extreme boundaries. The spread is driven by `source_base` and digit legality, so treat them as boundary references.

---

## 简体中文

**中国 GB/行标工况因二进制位串含非法数字归零；美国八进制口径 1.76×10^13，欧盟十进制口径 7×10^14，国际十六进制口径 6.71×10^17。**

> **核心结论**：同一套「二进制→十进制 · 按权展开」算法，在 4 组极端边界参数下输出 0、17,592,186,044,416、700,000,000,000,000、671,036,344,478,203,900。差异主因是 source_base 与位串合法性，不是国家标准公式不同。

## 一句话结论

同一套「二进制→十进制 · 按权展开」算法，在 4 组被标记为不同标准体系的工况下，输出从 **0** 一路跳到 **671,036,344,478,203,900**。这不是算法漂移，而是输入侧的 `source_base`、位串合法性与位宽共同作用的结果。

## 实测数据

| 工况标签 | source_base | binary_digits | bit_width | decimal_value | 状态 |
|---|---:|---:|---:|---:|---|
| 中国 GB/行标工况 | 2 | 150000000000000 | 17.065 | 0 | critical |
| 美国 ASME/ASTM 工况 | 8 | 400000000000000 | 28.09 | 17,592,186,044,416 | critical |
| 欧盟 EN/ISO 工况 | 10 | 700000000000000 | 41.32 | 700,000,000,000,000 | critical |
| 国际通用口径 | 16 | 950000000000000 | 52.345 | 671,036,344,478,203,900 | critical |

数据来源：`CV-1525` 的 `calculate(inputs, units)` 实跑结果；4 组均触发阈值索引 2，状态为 `critical`。

## 差异从哪里来

1. **中国 GB/行标工况为 0**：`source_base=2` 时，位串 `150000000000000` 含 `5` 等非二进制数字，属于非法输入，计算器按边界保护返回 0。这是输入校验，不是“中国标准算不出数”。
2. **美国 ASME/ASTM 工况 = 17,592,186,044,416**：`400000000000000` 按八进制解释，等于 `4×8^14 = 2^44`，落在 64 位无符号整数安全区内。
3. **欧盟 EN/ISO 工况 = 700,000,000,000,000**：`source_base=10` 时位串按十进制原样读取，结果与输入同量级。
4. **国际通用口径 = 671,036,344,478,203,900**：`950000000000000` 按十六进制解释，等于 `9×16^14 + 5×16^13`，是四组中位权累积最大的一个。

## 严谨性说明：极端工况边界参考

四组参数中的 `binary_digits` 达到 10^14 量级，`bit_width` 出现 17.065、28.09、41.32、52.345 这类非整数位宽，均不属于常规编码输入。它们被设计为压力测试边界，用于观察算法在非法位串、跨进制解释和超大位权下的行为。**结论应作为“极端工况边界参考”，不能直接外推为某个国家标准的日常换算结果。**

## 如何复现

- 打开 [二进制→十进制 · 按权展开](https://www.supercalculator.top/zh-cn/calc/cv-05-011--cv-1525)，逐组填入上表参数；
- 用 [UTF-8 字节 · 校验和](https://www.supercalculator.top/zh-cn/calc/cv-05-036--cv-1550) 交叉检查字节级编码与校验和；
- 若只做常规换算，把 `binary_digits` 控制在 64 位以内，并将 `bit_width` 设为整数。

## 结论

这组数据最有传播力的点不是“谁大谁小”，而是 **0 与 6.71×10^17 同框**：一个非法二进制位串就能让结果归零，一个十六进制位串可以把位权推到 10^17 量级。做进制换算时，先校验 `source_base` 与数字合法性，再谈结果。

## 常见问题

### 为什么中国 GB/行标工况的结果是 0？

因为 `source_base=2`，但位串 `150000000000000` 含数字 `5`，不是合法二进制；计算器按边界保护返回 0，属于输入校验结果。

### 美国 ASME/ASTM 工况的 17,592,186,044,416 是怎么算出来的？

`400000000000000` 按八进制解释，等于 `4×8^14 = 2^44 = 17,592,186,044,416`。

### 国际通用口径为什么最大？

`950000000000000` 按十六进制解释，等于 `9×16^14 + 5×16^13 = 671,036,344,478,203,900`，位权累积最高。

### 这些结果能直接代表不同国家标准的差异吗？

不能。四组标签是工况标签，参数是极端边界；差异主要由 `source_base` 和位串合法性驱动，应作为“极端工况边界参考”。

---

Full report / 完整报告: [https://www.supercalculator.top/insights/numeral-systems-encoding-standard-cross-case-11](https://www.supercalculator.top/insights/numeral-systems-encoding-standard-cross-case-11)
