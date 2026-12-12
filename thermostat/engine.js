// Browser port of wxstat/comfort.py and wxstat/schedule.py. Keep in step:
// tests/test_wxstat.py::test_js_engine_matches_python checks they agree.
(function (root) {
  const A = 17.625, B = 243.04, REF_DP_C = 12.0;
  const cToF = c => c * 9 / 5 + 32, fToC = f => (f - 32) * 5 / 9;
  const vp = dp => 6.1094 * Math.exp(A * dp / (B + dp));
  function dewpoint(t, rh) {
    rh = Math.min(Math.max(rh, 1), 100);
    const g = Math.log(rh / 100) + A * t / (B + t);
    return B * g / (A - g);
  }
  function heatIndex(tc, rh) {
    const t = cToF(tc);
    const simple = 0.5 * (t + 61 + (t - 68) * 1.2 + rh * 0.094);
    if ((simple + t) / 2 < 80) return fToC(simple);
    let hi = -42.379 + 2.04901523 * t + 10.14333127 * rh - 0.22475541 * t * rh
      - 6.83783e-3 * t * t - 5.481717e-2 * rh * rh + 1.22874e-3 * t * t * rh
      + 8.5282e-4 * t * rh * rh - 1.99e-6 * t * t * rh * rh;
    if (rh < 13 && t >= 80 && t <= 112) hi -= ((13 - rh) / 4) * Math.sqrt((17 - Math.abs(t - 95)) / 17);
    else if (rh > 85 && t >= 80 && t <= 87) hi += ((rh - 85) / 10) * ((87 - t) / 5);
    return fToC(hi);
  }
  const adaptive = (mean, lo = 22.5, hi = 25.5) => Math.min(hi, Math.max(lo, 0.31 * mean + 17.8));
  const estIndoorDp = dp => dp <= 12 ? dp : 12 + 0.45 * (dp - 12);
  const DEFAULTS = { min: 21.5, max: 27.5, heat: 20.5, offset: 0, dryAbove: 15.5, naive: 22.2 };

  function advise(t, rh, mean, indoorDp, cfg) {
    cfg = Object.assign({}, DEFAULTS, cfg || {});
    mean = mean == null ? t : mean;
    const dpOut = dewpoint(t, rh), hiOut = heatIndex(t, rh);
    const target = adaptive(mean) + cfg.offset;
    if (t < 16) return { setpoint_c: cfg.heat + cfg.offset, mode: 'heat', target, dpIn: dpOut, hiOut, dpOut,
      reason: 'Cold outside: heat to the winter setpoint.' };
    const dpIn = indoorDp == null ? estIndoorDp(dpOut) : indoorDp;
    const raw = target + 0.33 * (vp(REF_DP_C) - vp(dpIn));
    const sp = Math.min(cfg.max, Math.max(cfg.min, raw));
    let mode, reason;
    if (t <= sp - 1) {
      mode = dpOut < cfg.dryAbove ? 'fan_only' : 'dry';
      reason = mode === 'fan_only' ? 'Outside is cooler than the setpoint: no compressor needed.'
        : 'Outside is cool but muggy: dry the air instead of cooling it.';
    } else if (dpIn >= cfg.dryAbove) {
      mode = 'dry';
      reason = `Indoor air is sticky (dew point ${cToF(dpIn).toFixed(0)} F). Dry it at ${cToF(sp).toFixed(0)} F instead of over-cooling.`;
    } else {
      mode = 'cool';
      reason = `Indoor dew point is ${cToF(dpIn).toFixed(0)} F, so ${cToF(sp).toFixed(0)} F feels like ${cToF(target).toFixed(0)} F in normal air. No need to blast it colder.`;
    }
    return { setpoint_c: sp, mode, target, dpIn, hiOut, dpOut, reason };
  }

  const inWin = (h, s, e) => s <= e ? (h >= s && h < e) : (h >= s || h < e);

  // hours: [{t, rh, localHour}]
  function build(hours, opt) {
    opt = Object.assign({ sleepStart: 22, sleepEnd: 6, sleepOff: -0.5, peak: [16, 21], pre: 2, preC: -1, coastC: 1,
      indoorDp: null, cfg: {} }, opt || {});
    const cfg = Object.assign({}, DEFAULTS, opt.cfg);
    const mean = hours.reduce((s, h) => s + h.t, 0) / hours.length;
    return hours.map(h => {
      const a = advise(h.t, h.rh, mean, opt.indoorDp, cfg);
      let sp = a.setpoint_c; const tags = []; const cooling = a.mode === 'cool' || a.mode === 'dry';
      if (inWin(h.localHour, opt.sleepStart, opt.sleepEnd)) { sp += cooling ? opt.sleepOff : -1; tags.push('sleep'); }
      if (cooling && opt.peak) {
        const preStart = ((opt.peak[0] - opt.pre) % 24 + 24) % 24;
        if (inWin(h.localHour, preStart, opt.peak[0])) { sp += opt.preC; tags.push('pre-cool'); }
        else if (inWin(h.localHour, opt.peak[0], opt.peak[1])) { sp += opt.coastC; tags.push('coast'); }
      }
      if (cooling) sp = Math.min(cfg.max, Math.max(cfg.min, sp));
      return Object.assign({}, h, a, { base_c: a.setpoint_c, setpoint_c: Math.round(sp * 2) / 2, tags,
        naive_c: h.t >= 16 ? cfg.naive : cfg.heat });
    });
  }

  function load(hours, key) {
    let s = 0;
    for (const h of hours) if (h.t >= 16) {
      s += Math.max(0, h.t - h[key]);
      s += 0.15 * Math.max(0, vp(h.dpOut) - vp(12));
    }
    return s;
  }

  function blocks(hours) {
    const out = [];
    for (const h of hours) {
      const k = h.setpoint_c + '|' + h.mode + '|' + h.tags.join(',');
      const last = out[out.length - 1];
      if (last && last.k === k) { last.hours++; continue; }
      out.push({ k, start: h.localHour, hours: 1, setpoint_c: h.setpoint_c, mode: h.mode, tags: h.tags });
    }
    return out;
  }

  root.WX = { cToF, fToC, dewpoint, heatIndex, vp, adaptive, advise, build, load, blocks, DEFAULTS };
})(typeof window !== 'undefined' ? window : globalThis);
