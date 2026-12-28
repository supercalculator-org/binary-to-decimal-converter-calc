/* eslint-disable */
// Auto-exported from items_workspaces/CV-1525.json -> implementation.js_code
// Calculator CV-1525 | slug cv-05-011--cv-1525 | https://www.supercalculator.top/calc/cv-05-011--cv-1525
// Standard ref: AUTH-CV-SI
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const steps = [];
  const inp = inputs || {};
  const u = units || {};
  const BASE_MAP = { '2': 2, '8': 8, '10': 10, '16': 16 };

  const rawDigits = (inp.binary_digits !== undefined && inp.binary_digits !== null) ? inp.binary_digits : 101101;
  const sourceBaseKey = String((inp.source_base !== undefined && inp.source_base !== null) ? inp.source_base : '2');
  const bitWidthRaw = Number((inp.bit_width !== undefined && inp.bit_width !== null) ? inp.bit_width : 8);
  const signedMode = String((inp.signed_mode !== undefined && inp.signed_mode !== null) ? inp.signed_mode : 'unsigned');

  const base = BASE_MAP[sourceBaseKey] || 2;
  let bw = Math.floor(bitWidthRaw);
  if (!isFinite(bw)) { bw = 8; }
  const bitWidth = Math.max(1, Math.min(64, bw));

  let digitStr = String(rawDigits).trim();
  let negative = false;
  if (digitStr.charAt(0) === '-') { negative = true; digitStr = digitStr.slice(1); }
  digitStr = digitStr.replace(/^0+(?=.)/, '');
  if (digitStr === '') { digitStr = '0'; }

  steps.push({
    step_no: 1,
    key: 'normalize',
    formula: 'D = strip_leading_zeros(raw)',
    substituted: 'raw=' + rawDigits + ', base=' + base + ', width=' + bitWidth,
    value: digitStr.length,
    unit: 'digit'
  });

  let decimal = 0;
  const n = digitStr.length;
  for (let i = 0; i < n; i++) {
    const ch = digitStr.charAt(i).toUpperCase();
    const d = parseInt(ch, 16);
    if (isNaN(d) || d >= base) {
      return {
        outputs: { decimal_value: 0, bit_count: 0, weighted_sum: 0, max_unsigned: 0, utilization_ratio: 0, signed_decimal: 0 },
        steps: steps.concat([{ step_no: 2, key: 'invalid_digit', formula: 'd_i < base', substituted: 'char=' + ch + ', base=' + base, value: 0, unit: 'empty' }]),
        status: 'critical',
        triggered_threshold_index: 2
      };
    }
    const power = n - 1 - i;
    const term = d * Math.pow(base, power);
    decimal += term;
    steps.push({
      step_no: 2 + i,
      key: 'digit_' + i,
      formula: 'd_i * base^p',
      substituted: d + ' * ' + base + '^' + power + ' = ' + term,
      value: term,
      unit: 'empty'
    });
  }

  if (negative) { decimal = -decimal; }

  const bitCount = decimal === 0 ? 1 : Math.floor(Math.log2(Math.abs(decimal))) + 1;
  const maxUnsigned = Math.pow(2, bitWidth) - 1;
  const utilization = maxUnsigned > 0 ? (Math.abs(decimal) / maxUnsigned) * 100 : 0;

  let signedDecimal = decimal;
  if (signedMode === 'twos_complement' && decimal >= 0) {
    const half = Math.pow(2, bitWidth - 1);
    if (decimal >= half) { signedDecimal = decimal - Math.pow(2, bitWidth); }
  }

  let status = 'safe';
  let idx = 0;
  if (bitCount > bitWidth || Math.abs(decimal) >= maxUnsigned) { status = 'critical'; idx = 2; }
  else if (utilization >= 80) { status = 'warning'; idx = 1; }

  steps.push({
    step_no: 2 + n,
    key: 'aggregate',
    formula: 'V = sum(d_i * base^p_i)',
    substituted: 'V = ' + decimal,
    value: decimal,
    unit: 'empty'
  });
  steps.push({
    step_no: 3 + n,
    key: 'threshold',
    formula: 'U = |V| / (2^w - 1) * 100',
    substituted: 'U = ' + utilization.toFixed(2) + '%',
    value: utilization,
    unit: '%'
  });

  return {
    outputs: {
      decimal_value: decimal,
      bit_count: bitCount,
      weighted_sum: decimal,
      max_unsigned: maxUnsigned,
      utilization_ratio: utilization,
      signed_decimal: signedDecimal
    },
    steps: steps,
    status: status,
    triggered_threshold_index: idx
  };
}

module.exports = { calculate };
