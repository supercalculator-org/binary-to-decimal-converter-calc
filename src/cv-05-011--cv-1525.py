# Auto-exported from items_workspaces/CV-1525.json -> implementation.python_code
# Calculator CV-1525 | slug cv-05-011--cv-1525 | https://www.supercalculator.top/calc/cv-05-011--cv-1525
# Standard ref: AUTH-CV-SI
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math

def calculate(inputs: dict, units: dict) -> dict:
    steps = []
    inp = inputs or {}
    u = units or {}
    BASE_MAP = {"2": 2, "8": 8, "10": 10, "16": 16}

    raw_digits = inp.get("binary_digits", 101101)
    if raw_digits is None:
        raw_digits = 101101
    source_base_key = str(inp.get("source_base", "2"))
    bit_width_raw = inp.get("bit_width", 8)
    if bit_width_raw is None:
        bit_width_raw = 8
    try:
        bw = int(float(bit_width_raw))
    except (TypeError, ValueError):
        bw = 8
    bit_width = max(1, min(64, bw))
    signed_mode = str(inp.get("signed_mode", "unsigned"))

    base = BASE_MAP.get(source_base_key, 2)

    digit_str = str(raw_digits).strip()
    negative = False
    if digit_str.startswith("-"):
        negative = True
        digit_str = digit_str[1:]
    digit_str = digit_str.lstrip("0")
    if digit_str == "":
        digit_str = "0"

    steps.append({
        "step_no": 1,
        "key": "normalize",
        "formula": "D = strip_leading_zeros(raw)",
        "substituted": "raw=" + str(raw_digits) + ", base=" + str(base) + ", width=" + str(bit_width),
        "value": len(digit_str),
        "unit": "digit"
    })

    decimal = 0
    n = len(digit_str)
    for i in range(n):
        ch = digit_str[i].upper()
        try:
            d = int(ch, 16)
        except ValueError:
            d = -1
        if d < 0 or d >= base:
            steps.append({
                "step_no": 2,
                "key": "invalid_digit",
                "formula": "d_i < base",
                "substituted": "char=" + ch + ", base=" + str(base),
                "value": 0,
                "unit": "empty"
            })
            return {
                "outputs": {
                    "decimal_value": 0,
                    "bit_count": 0,
                    "weighted_sum": 0,
                    "max_unsigned": 0,
                    "utilization_ratio": 0,
                    "signed_decimal": 0
                },
                "steps": steps,
                "status": "critical",
                "triggered_threshold_index": 2
            }
        power = n - 1 - i
        term = d * (base ** power)
        decimal += term
        steps.append({
            "step_no": 2 + i,
            "key": "digit_" + str(i),
            "formula": "d_i * base^p",
            "substituted": str(d) + " * " + str(base) + "^" + str(power) + " = " + str(term),
            "value": term,
            "unit": "empty"
        })

    if negative:
        decimal = -decimal

    if decimal == 0:
        bit_count = 1
    else:
        bit_count = int(math.floor(math.log2(abs(decimal)))) + 1

    max_unsigned = (2 ** bit_width) - 1
    utilization = (abs(decimal) / max_unsigned * 100.0) if max_unsigned > 0 else 0.0

    signed_decimal = decimal
    if signed_mode == "twos_complement" and decimal >= 0:
        half = 2 ** (bit_width - 1)
        if decimal >= half:
            signed_decimal = decimal - (2 ** bit_width)

    status = "safe"
    idx = 0
    if bit_count > bit_width or abs(decimal) >= max_unsigned:
        status = "critical"
        idx = 2
    elif utilization >= 80.0:
        status = "warning"
        idx = 1

    steps.append({
        "step_no": 2 + n,
        "key": "aggregate",
        "formula": "V = sum(d_i * base^p_i)",
        "substituted": "V = " + str(decimal),
        "value": decimal,
        "unit": "empty"
    })
    steps.append({
        "step_no": 3 + n,
        "key": "threshold",
        "formula": "U = |V| / (2^w - 1) * 100",
        "substituted": "U = " + format(utilization, ".2f") + "%",
        "value": utilization,
        "unit": "%"
    })

    return {
        "outputs": {
            "decimal_value": decimal,
            "bit_count": bit_count,
            "weighted_sum": decimal,
            "max_unsigned": max_unsigned,
            "utilization_ratio": utilization,
            "signed_decimal": signed_decimal
        },
        "steps": steps,
        "status": status,
        "triggered_threshold_index": idx
    }


if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'binary_digits': 101101, 'source_base': '2', 'bit_width': 8, 'signed_mode': 'unsigned'}, {'binary_digits': 'empty', 'source_base': 'empty', 'bit_width': 'bit', 'signed_mode': 'empty'}), ensure_ascii=False, indent=2))
