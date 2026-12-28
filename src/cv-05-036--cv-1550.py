# Auto-exported from items_workspaces/CV-1550.json -> implementation.python_code
# Calculator CV-1550 | slug cv-05-036--cv-1550 | https://www.supercalculator.top/calc/cv-05-036--cv-1550
# Standard ref: AUTH-CV-SI
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math

def calculate(inputs: dict, units: dict) -> dict:
    steps = []
    inp = inputs or {}
    u = units or {}

    cp = inp.get('codepoint', 20013)
    try:
        cp = float(cp)
    except (TypeError, ValueError):
        cp = 20013.0
    if not math.isfinite(cp):
        cp = 20013.0
    cp = int(math.floor(cp))
    cp = max(0, min(1114111, cp))
    if 0xD800 <= cp <= 0xDFFF:
        cp = 0xFFFD

    n = inp.get('char_count', 1)
    try:
        n = float(n)
    except (TypeError, ValueError):
        n = 1.0
    if not math.isfinite(n):
        n = 1.0
    n = int(math.floor(n))
    n = max(1, min(100000, n))

    encoding = str(inp.get('encoding', 'utf8'))
    algo = str(inp.get('checksum_algo', 'crc32'))

    steps.append({'step_no': 1, 'key': 'codepoint', 'formula': 'cp = clamp(floor(codepoint), 0, 0x10FFFF)', 'substituted': 'cp = ' + str(cp), 'value': cp, 'unit': 'code point'})
    steps.append({'step_no': 2, 'key': 'char_count', 'formula': 'n = clamp(floor(char_count), 1, 100000)', 'substituted': 'n = ' + str(n), 'value': n, 'unit': 'char'})

    def utf8_bytes(c):
        if c < 0x80:
            return [c]
        if c < 0x800:
            return [0xC0 | (c >> 6), 0x80 | (c & 0x3F)]
        if c < 0x10000:
            return [0xE0 | (c >> 12), 0x80 | ((c >> 6) & 0x3F), 0x80 | (c & 0x3F)]
        return [0xF0 | (c >> 18), 0x80 | ((c >> 12) & 0x3F), 0x80 | ((c >> 6) & 0x3F), 0x80 | (c & 0x3F)]

    unit_bytes = utf8_bytes(cp)
    bytes_per_char = len(unit_bytes)
    total_bytes = bytes_per_char * n

    steps.append({'step_no': 3, 'key': 'utf8_bytes_per_char', 'formula': 'L = 1 (cp<0x80) | 2 (cp<0x800) | 3 (cp<0x10000) | 4 (cp<=0x10FFFF)', 'substituted': 'L = ' + str(bytes_per_char), 'value': bytes_per_char, 'unit': 'byte'})
    steps.append({'step_no': 4, 'key': 'total_utf8_bytes', 'formula': 'B = L × n', 'substituted': 'B = ' + str(bytes_per_char) + ' × ' + str(n) + ' = ' + str(total_bytes), 'value': total_bytes, 'unit': 'byte'})

    buf = bytearray()
    for _ in range(n):
        buf.extend(unit_bytes)

    checksum = 0
    if algo == 'crc32':
        table = []
        for i in range(256):
            c = i
            for _ in range(8):
                if c & 1:
                    c = 0xEDB88320 ^ (c >> 1)
                else:
                    c = c >> 1
            table.append(c & 0xFFFFFFFF)
        c = 0xFFFFFFFF
        for b in buf:
            c = table[(c ^ b) & 0xFF] ^ (c >> 8)
        checksum = (c ^ 0xFFFFFFFF) & 0xFFFFFFFF
    elif algo == 'adler32':
        a = 1
        b = 0
        for x in buf:
            a = (a + x) % 65521
            b = (b + a) % 65521
        checksum = ((b << 16) | a) & 0xFFFFFFFF
    elif algo == 'xor8':
        x = 0
        for b in buf:
            x ^= b
        checksum = x
    else:
        s = 0
        for b in buf:
            s = (s + b) & 0xFF
        checksum = s

    steps.append({'step_no': 5, 'key': 'checksum_value', 'formula': 'C = checksum(bytes, algo)', 'substituted': 'C = ' + str(checksum) + ' (' + algo + ')', 'value': checksum, 'unit': 'checksum'})

    product = total_bytes * checksum
    density = (checksum / total_bytes) if total_bytes > 0 else 0.0

    steps.append({'step_no': 6, 'key': 'byte_checksum_product', 'formula': 'P = B × C', 'substituted': 'P = ' + str(total_bytes) + ' × ' + str(checksum) + ' = ' + str(product), 'value': product, 'unit': 'byte·checksum'})
    steps.append({'step_no': 7, 'key': 'checksum_density', 'formula': 'D = C / B', 'substituted': 'D = ' + str(checksum) + ' / ' + str(total_bytes) + ' = ' + format(density, '.6f'), 'value': density, 'unit': 'checksum/byte'})

    if encoding in ('utf16le', 'utf16be'):
        encoded_length = (2 if cp < 0x10000 else 4) * n
    elif encoding == 'ascii':
        encoded_length = n if cp < 0x80 else 0
    elif encoding == 'base64':
        encoded_length = int(math.ceil(total_bytes / 3.0)) * 4
    else:
        encoded_length = total_bytes

    steps.append({'step_no': 8, 'key': 'encoded_length', 'formula': 'E = f(encoding, B, n)', 'substituted': 'E = ' + str(encoded_length) + ' (' + encoding + ')', 'value': encoded_length, 'unit': 'byte'})

    status = 'safe'
    idx = 0
    if total_bytes > 65536:
        status = 'critical'
        idx = 2
    elif total_bytes > 4096:
        status = 'warning'
        idx = 1

    steps.append({'step_no': 9, 'key': 'status', 'formula': 'B ≤ 4096 → safe; 4096 < B ≤ 65536 → warning; B > 65536 → critical', 'substituted': 'B = ' + str(total_bytes) + ' → ' + status, 'value': idx, 'unit': 'level'})

    return {
        'outputs': {
            'utf8_bytes_per_char': bytes_per_char,
            'total_utf8_bytes': total_bytes,
            'checksum_value': checksum,
            'byte_checksum_product': product,
            'checksum_density': density,
            'encoded_length': encoded_length
        },
        'steps': steps,
        'status': status,
        'triggered_threshold_index': idx
    }


if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'codepoint': 20013, 'char_count': 1, 'encoding': 'utf8', 'checksum_algo': 'crc32'}, {'codepoint': 'empty', 'char_count': 'empty', 'encoding': 'empty', 'checksum_algo': 'empty'}), ensure_ascii=False, indent=2))
