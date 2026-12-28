/* eslint-disable */
// Auto-exported from items_workspaces/CV-1550.json -> implementation.js_code
// Calculator CV-1550 | slug cv-05-036--cv-1550 | https://www.supercalculator.top/calc/cv-05-036--cv-1550
// Standard ref: AUTH-CV-SI
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const steps = [];
  const inp = inputs || {};
  const u = units || {};

  let cp = inp.codepoint !== undefined && inp.codepoint !== null ? Number(inp.codepoint) : 20013;
  if (!isFinite(cp)) cp = 20013;
  cp = Math.floor(cp);
  cp = Math.max(0, Math.min(1114111, cp));
  if (cp >= 0xD800 && cp <= 0xDFFF) cp = 0xFFFD;

  let n = inp.char_count !== undefined && inp.char_count !== null ? Number(inp.char_count) : 1;
  if (!isFinite(n)) n = 1;
  n = Math.floor(n);
  n = Math.max(1, Math.min(100000, n));

  const encoding = String(inp.encoding !== undefined && inp.encoding !== null ? inp.encoding : 'utf8');
  const algo = String(inp.checksum_algo !== undefined && inp.checksum_algo !== null ? inp.checksum_algo : 'crc32');

  steps.push({ step_no: 1, key: 'codepoint', formula: 'cp = clamp(floor(codepoint), 0, 0x10FFFF)', substituted: 'cp = ' + cp, value: cp, unit: 'code point' });
  steps.push({ step_no: 2, key: 'char_count', formula: 'n = clamp(floor(char_count), 1, 100000)', substituted: 'n = ' + n, value: n, unit: 'char' });

  function utf8Bytes(c) {
    if (c < 0x80) return [c];
    if (c < 0x800) return [0xC0 | (c >> 6), 0x80 | (c & 0x3F)];
    if (c < 0x10000) return [0xE0 | (c >> 12), 0x80 | ((c >> 6) & 0x3F), 0x80 | (c & 0x3F)];
    return [0xF0 | (c >> 18), 0x80 | ((c >> 12) & 0x3F), 0x80 | ((c >> 6) & 0x3F), 0x80 | (c & 0x3F)];
  }

  const unitBytes = utf8Bytes(cp);
  const bytesPerChar = unitBytes.length;
  const totalBytes = bytesPerChar * n;

  steps.push({ step_no: 3, key: 'utf8_bytes_per_char', formula: 'L = 1 (cp<0x80) | 2 (cp<0x800) | 3 (cp<0x10000) | 4 (cp<=0x10FFFF)', substituted: 'L = ' + bytesPerChar, value: bytesPerChar, unit: 'byte' });
  steps.push({ step_no: 4, key: 'total_utf8_bytes', formula: 'B = L × n', substituted: 'B = ' + bytesPerChar + ' × ' + n + ' = ' + totalBytes, value: totalBytes, unit: 'byte' });

  const buf = new Uint8Array(totalBytes);
  for (let i = 0; i < n; i++) buf.set(unitBytes, i * bytesPerChar);

  let checksum = 0;
  if (algo === 'crc32') {
    const t = new Uint32Array(256);
    for (let i = 0; i < 256; i++) {
      let c = i;
      for (let k = 0; k < 8; k++) c = (c & 1) ? (0xEDB88320 ^ (c >>> 1)) : (c >>> 1);
      t[i] = c >>> 0;
    }
    let c = 0xFFFFFFFF;
    for (let i = 0; i < buf.length; i++) c = t[(c ^ buf[i]) & 0xFF] ^ (c >>> 8);
    checksum = (c ^ 0xFFFFFFFF) >>> 0;
  } else if (algo === 'adler32') {
    let a = 1, b = 0;
    for (let i = 0; i < buf.length; i++) { a = (a + buf[i]) % 65521; b = (b + a) % 65521; }
    checksum = ((b << 16) | a) >>> 0;
  } else if (algo === 'xor8') {
    let x = 0;
    for (let i = 0; i < buf.length; i++) x ^= buf[i];
    checksum = x;
  } else {
    let s = 0;
    for (let i = 0; i < buf.length; i++) s = (s + buf[i]) & 0xFF;
    checksum = s;
  }

  steps.push({ step_no: 5, key: 'checksum_value', formula: 'C = checksum(bytes, algo)', substituted: 'C = ' + checksum + ' (' + algo + ')', value: checksum, unit: 'checksum' });

  const product = totalBytes * checksum;
  const density = totalBytes > 0 ? checksum / totalBytes : 0;

  steps.push({ step_no: 6, key: 'byte_checksum_product', formula: 'P = B × C', substituted: 'P = ' + totalBytes + ' × ' + checksum + ' = ' + product, value: product, unit: 'byte·checksum' });
  steps.push({ step_no: 7, key: 'checksum_density', formula: 'D = C / B', substituted: 'D = ' + checksum + ' / ' + totalBytes + ' = ' + density.toFixed(6), value: density, unit: 'checksum/byte' });

  let encodedLength = totalBytes;
  if (encoding === 'utf16le' || encoding === 'utf16be') {
    encodedLength = (cp < 0x10000 ? 2 : 4) * n;
  } else if (encoding === 'ascii') {
    encodedLength = cp < 0x80 ? n : 0;
  } else if (encoding === 'base64') {
    encodedLength = Math.ceil(totalBytes / 3) * 4;
  }

  steps.push({ step_no: 8, key: 'encoded_length', formula: 'E = f(encoding, B, n)', substituted: 'E = ' + encodedLength + ' (' + encoding + ')', value: encodedLength, unit: 'byte' });

  let status = 'safe';
  let idx = 0;
  if (totalBytes > 65536) { status = 'critical'; idx = 2; }
  else if (totalBytes > 4096) { status = 'warning'; idx = 1; }

  steps.push({ step_no: 9, key: 'status', formula: 'B ≤ 4096 → safe; 4096 < B ≤ 65536 → warning; B > 65536 → critical', substituted: 'B = ' + totalBytes + ' → ' + status, value: idx, unit: 'level' });

  return {
    outputs: {
      utf8_bytes_per_char: bytesPerChar,
      total_utf8_bytes: totalBytes,
      checksum_value: checksum,
      byte_checksum_product: product,
      checksum_density: density,
      encoded_length: encodedLength
    },
    steps: steps,
    status: status,
    triggered_threshold_index: idx
  };
}

module.exports = { calculate };
