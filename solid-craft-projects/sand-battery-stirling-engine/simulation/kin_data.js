/*
 * Solar concentrator kinematics: sun position, the two single-motor linkages,
 * and a ray tracer that measures where the reflected light actually lands.
 *
 * World frame: x = east, y = north, z = up, metres.
 *
 * The one fact everything rests on: a flat mirror sends sunlight to a target
 * when its normal bisects the sun direction S and the target direction T.
 *
 *   Line focus (push rod): in the plane across the mirror axes every mirror
 *   needs angle (alpha + phi_i) / 2, where alpha is the sun's angle and phi_i
 *   is the fixed angle to the receiver. d(angle)/d(alpha) = 1/2 for every
 *   mirror, so one push rod on equal parallel cranks turns all of them
 *   exactly right, each with its own fixed mounting offset phi_i / 2.
 *
 *   Point focus (sun frame): put a sliding ball bushing for mirror i at
 *   Q_i = O_i - a*T_i - a*S. The rod through the pivot O_i and Q_i is then
 *   along S + T_i, the bisector. Every Q_i moves by the same vector -a*S, so
 *   all the bushings sit on ONE rigid frame that only translates. Two
 *   motors move it: one turns a polar shaft with the hour, the other tilts
 *   the crank arm on that shaft to the season (the sun's declination).
 *
 * Works in the browser (window.SolarK) and in Node (require).
 */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.SolarK = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  const D2R = Math.PI / 180, R2D = 180 / Math.PI;
  const add = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
  const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
  const mul = (a, s) => [a[0] * s, a[1] * s, a[2] * s];
  const madd = (a, b, s) => [a[0] + b[0] * s, a[1] + b[1] * s, a[2] + b[2] * s];
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const len = a => Math.hypot(a[0], a[1], a[2]);
  const unit = a => mul(a, 1 / len(a));
  const clamp = (x, lo, hi) => Math.min(hi, Math.max(lo, x));

  // Rotate x by rotation vector r (axis * angle), Rodrigues formula.
  function rotv(x, r) {
    const th = len(r);
    if (th < 1e-15) return add(x, cross(r, x));
    const k = mul(r, 1 / th), c = Math.cos(th), s = Math.sin(th);
    return add(add(mul(x, c), mul(cross(k, x), s)), mul(k, dot(k, x) * (1 - c)));
  }

  // Small seeded RNG so "build error" patterns are repeatable.
  function rng(seed) {
    let t = seed >>> 0;
    return () => {
      t += 0x6D2B79F5;
      let r = Math.imul(t ^ (t >>> 15), 1 | t);
      r ^= r + Math.imul(r ^ (r >>> 7), 61 | r);
      return ((r ^ (r >>> 14)) >>> 0) / 4294967296;
    };
  }
  function inBall(r) {
    for (;;) {
      const v = [r() * 2 - 1, r() * 2 - 1, r() * 2 - 1];
      if (dot(v, v) <= 1) return v;
    }
  }

  function solve3(A, b) {
    const det3 = M => M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
      - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
      + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]);
    const D = det3(A);
    const col = (j) => A.map((row, i) => row.map((x, k) => (k === j ? b[i] : x)));
    return { x: [det3(col(0)) / D, det3(col(1)) / D, det3(col(2)) / D], det: D };
  }

  /* ---------------- Sun ---------------- */

  // Solar declination in degrees (Spencer 1971), day of year 1..365.
  function declination(doy) {
    const g = 2 * Math.PI * (doy - 1) / 365;
    return R2D * (0.006918 - 0.399912 * Math.cos(g) + 0.070257 * Math.sin(g)
      - 0.006758 * Math.cos(2 * g) + 0.000907 * Math.sin(2 * g)
      - 0.002697 * Math.cos(3 * g) + 0.00148 * Math.sin(3 * g));
  }

  // e = east, p = Earth's axis (polar), m = up along the celestial equator at noon.
  function axes(lat) {
    const f = lat * D2R;
    return { e: [1, 0, 0], p: [0, Math.cos(f), Math.sin(f)], m: [0, -Math.sin(f), Math.cos(f)] };
  }

  // Sun unit vector from hour angle (deg, + = afternoon) and declination (deg).
  function sunDir(lat, Hdeg, decDeg) {
    const { e, p, m } = axes(lat), H = Hdeg * D2R, d = decDeg * D2R;
    return add(mul(p, Math.sin(d)), add(mul(m, Math.cos(d) * Math.cos(H)), mul(e, -Math.cos(d) * Math.sin(H))));
  }

  function sun(lat, doy, hour) {
    const dec = declination(doy), H = 15 * (hour - 12), S = sunDir(lat, H, dec);
    return { S, dec, H, alt: Math.asin(clamp(S[2], -1, 1)) * R2D, az: (Math.atan2(S[0], S[1]) * R2D + 360) % 360 };
  }

  function dayLength(lat, dec) {
    const c = -Math.tan(lat * D2R) * Math.tan(dec * D2R);
    if (c >= 1) return { rise: 12, set: 12 };
    if (c <= -1) return { rise: 0, set: 24 };
    const h = Math.acos(c) * R2D / 15;
    return { rise: 12 - h, set: 12 + h };
  }

  /* ---------------- Configuration ---------------- */

  const DEFAULTS = {
    mode: 'point', lat: 35, doy: 172, hour: 10, n: 10, m: 4,
    tol: 0,            // build error, mm
    dni: 900,          // direct normal irradiance, W/m2
    rho: 0.92,         // mirror reflectance
    slope: 2,          // mirror slope error, mrad (blurs the spot)
    point: { size: 0.5, spacing: 0.7, rowSpacing: 0.9, pivotH: 1.4, recvOff: 3, recvH: 5.5, recvSize: 0.6, a: 0.3, modA: 0.4, declAuto: true, declDoy: 172 },
    line: { width: 0.25, length: 1.6, spacing: 0.32, pivotH: 0.9, recvH: 4.5, recvW: 0.35, polar: true, crank: 0.12, circR: 3 }
  };

  // Build sizes. "proto" is a desk model from craft-store mirror tiles.
  const PRESETS = {
    full: { point: { size: 0.5, spacing: 0.7, rowSpacing: 0.9, pivotH: 1.4, recvOff: 3, recvH: 5.5, recvSize: 0.6, a: 0.3, modA: 0.4 },
      line: { width: 0.25, length: 1.6, spacing: 0.32, pivotH: 0.9, recvH: 4.5, recvW: 0.35, crank: 0.12, circR: 3 } },
    proto: { point: { size: 0.05, spacing: 0.075, rowSpacing: 0.09, pivotH: 0.14, recvOff: 0.3, recvH: 0.55, recvSize: 0.08, a: 0.03, modA: 0.04 },
      line: { width: 0.03, length: 0.2, spacing: 0.04, pivotH: 0.1, recvH: 0.5, recvW: 0.045, crank: 0.015, circR: 0.3 } }
  };

  function config(over) {
    const c = JSON.parse(JSON.stringify(DEFAULTS));
    const pre = PRESETS[(over && over.preset) || 'full'];
    Object.assign(c.point, pre.point); Object.assign(c.line, pre.line);
    if (over) {
      for (const k in over) {
        if (k === 'point' || k === 'line') Object.assign(c[k], over[k]);
        else c[k] = over[k];
      }
    }
    return c;
  }

  /* ---------------- Point focus: the sun frame ---------------- */

  // A grid of n mirrors east-west by m rows. Row 0 is nearest the receiver,
  // later rows step away from the equator. Mirror index i = row * n + column.
  function buildPoint(c) {
    const P = c.point, n = c.n, m = c.m || 1, N = n * m, ys = c.lat >= 0 ? 1 : -1, ax = axes(c.lat), a = P.a, u = P.size / 0.5;
    const rowSp = P.rowSpacing, depth = (m - 1) * rowSp;
    // Raise the receiver for deep fields so back rows see over the front rows.
    const recvH = Math.max(P.recvH, P.pivotH + 0.45 * (P.recvOff + depth));
    const recv = [0, -ys * P.recvOff, recvH];
    const r = rng(1234);
    const mirrors = [];
    let maxDist = 0;
    for (let j = 0; j < m; j++) {
      for (let k = 0; k < n; k++) {
        const O = [(k - (n - 1) / 2) * P.spacing, ys * j * rowSp, P.pivotH];
        const T = unit(sub(recv, O));
        const B = madd(O, T, -a);                       // bushing home position on the frame
        const Bb = add(B, mul(inBall(r), c.tol / 1000)); // as built
        maxDist = Math.max(maxDist, len(sub(recv, O)));
        mirrors.push({ O, T, B, Bb, row: j, col: k });
      }
    }
    // Neighbours that can shade or block each mirror (two steps each way).
    const nb = mirrors.map(mi => {
      const out = [];
      for (let j = Math.max(0, mi.row - 2); j <= Math.min(m - 1, mi.row + 2); j++)
        for (let k = Math.max(0, mi.col - 2); k <= Math.min(n - 1, mi.col + 2); k++)
          if (j !== mi.row || k !== mi.col) out.push(j * n + k);
      return out;
    });
    const at = (j, k) => mirrors[j * n + k].B;
    // Each row's bushings lie in one plane (that row's line and the receiver),
    // so the frame is a set of flat row plates joined by two end spines.
    const rowN = [], rowW = [], rowE = [];
    for (let j = 0; j < m; j++) {
      rowN.push(unit(cross([1, 0, 0], sub(recv, [0, ys * j * rowSp, P.pivotH]))));
      rowW.push(add(at(j, 0), [-0.45 * u, 0, 0]));
      rowE.push(add(at(j, n - 1), [0.45 * u, 0, 0]));
    }
    const mid = Math.floor((m - 1) / 2);
    const FE = rowE[mid];       // master crank (both motors)
    const FW = rowW[0];         // passive link, west end of the front row
    const FM = rowW[m - 1];     // passive link, west end of the back row
    const recvSize = Math.max(P.recvSize, P.size + 0.012 * maxDist);
    const nP = unit(sub([0, ys * depth / 2, P.pivotH], recv));
    const sP = unit(sub(ax.e, mul(nP, dot(ax.e, nP))));
    const tP = cross(nP, sP);
    return {
      kind: 'point', N, n, m, rowSp, depth, a, u, ax, ys, recv, recvH, mirrors, nb, FE, FW, FM, mid,
      rowN, rowW, rowE, planeN: rowN[0],
      half: P.size / 2,
      plate: { P: recv, n: nP, s: sP, t: tP, hs: recvSize / 2, ht: recvSize / 2, es: 1.5 * recvSize, et: 1.5 * recvSize }
    };
  }

  // Solve the linkage for the sun direction the drive is set to (Sm).
  // Master crank: polar shaft through FE, arm of length a pointing along -Sm,
  // ending in a universal joint (axes: polar on the frame, declination hinge
  // on the arm). Two ball-ended links of length a from fixed anchors FW, FM.
  // Unknown: the frame's rotation r (its translation follows from the master).
  function solvePoint(g, Sm) {
    const a = g.a, p = g.ax.p;
    const tip = madd(g.FE, Sm, -a);
    const d = sub(tip, g.FE);
    const kdec = unit(cross(p, mul(Sm, -1)));
    const pose = (X, r) => add(add(rotv(sub(X, g.FE), r), g.FE), d);
    const F = (r) => {
      const w = sub(pose(g.FW, r), g.FW), m = sub(pose(g.FM, r), g.FM);
      return [dot(rotv(p, r), kdec), (dot(w, w) - a * a) / (2 * a), (dot(m, m) - a * a) / (2 * a)];
    };
    let r = [0, 0, 0], det = 0;
    for (let it = 0; it < 10; it++) {
      const f0 = F(r);
      const J = [[], [], []], h = 1e-7;
      for (let j = 0; j < 3; j++) {
        const rr = r.slice(); rr[j] += h;
        const fj = F(rr);
        for (let i = 0; i < 3; i++) J[i][j] = (fj[i] - f0[i]) / h;
      }
      const s = solve3(J, f0.map(x => -x));
      det = s.det;
      if (Math.max(Math.abs(f0[0]), Math.abs(f0[1]), Math.abs(f0[2])) < 1e-13) break;
      r = add(r, s.x);
    }
    const res = F(r);
    const mirrors = g.mirrors.map(mi => {
      const Q = pose(mi.Bb, r);
      const n = unit(sub(mi.O, Q));
      const th2 = Math.asin(clamp(n[0], -1, 1));
      const th1 = Math.atan2(-n[1], n[2]);
      const c1 = Math.cos(th1), s1 = Math.sin(th1), c2 = Math.cos(th2), s2 = Math.sin(th2);
      return {
        O: mi.O, Q, n, th1, th2, c: mi.O,
        u: [c2, s1 * s2, -c1 * s2], v: [0, c1, s1], hu: g.half, hv: g.half,
        slide: len(sub(mi.O, Q))
      };
    });
    return {
      d, r, tip, kdec, mirrors, det,
      twist: len(r), residual: Math.max(...res.map(Math.abs)),
      linkW: pose(g.FW, r), linkM: pose(g.FM, r), pose: X => pose(X, r)
    };
  }

  /* ---------------- Line focus: push rod ---------------- */

  function buildLine(c) {
    const L = c.line, N = c.n, ax = axes(c.lat), u = L.width / 0.25;
    const A = L.polar ? ax.p : [0, 1, 0];   // mirror shaft axis
    const e = [1, 0, 0], uu = cross(e, A);   // "up" across the shafts
    const hr = L.recvH - L.pivotH;
    const R0 = madd([0, 0, L.pivotH], uu, hr);
    const r = rng(99);
    const mirrors = [];
    let dSum = 0;
    for (let i = 0; i < N; i++) {
      const x = (i - (N - 1) / 2) * L.spacing;
      const phi = Math.atan2(-x, hr);
      dSum += Math.hypot(x, hr);
      mirrors.push({ O: [x, 0, L.pivotH], phi, off: phi / 2, pinErr: (r() * 2 - 1) * c.tol / 1000 });
    }
    return {
      kind: 'line', N, A, e, u: uu, scale: u, R0, hr, mirrors, crank: L.crank, ax, polar: L.polar, meanD: dSum / N,
      OM: [(N / 2 + 1.1) * L.spacing, 0, L.pivotH],
      halfL: L.length / 2, halfW: L.width / 2,
      plate: { P: R0, n: mul(uu, -1), s: A, t: e, hs: (L.length + 0.4 * u) / 2, ht: L.recvW / 2, es: 1.6 * u, et: 0.8 * u }
    };
  }

  function solveLine(g, Sm) {
    const e = g.e, u = g.u;
    const alpha = Math.atan2(dot(Sm, e), dot(Sm, u));
    const psi = clamp(alpha / 2, -60 * D2R, 60 * D2R);
    const mirrors = g.mirrors.map(mi => {
      const psiI = Math.asin(clamp(Math.sin(psi) - mi.pinErr / g.crank, -1, 1));
      const beta = psiI + mi.off;
      const n = add(mul(e, Math.sin(beta)), mul(u, Math.cos(beta)));
      const across = sub(mul(e, Math.cos(beta)), mul(u, Math.sin(beta)));
      return { O: mi.O, c: mi.O, n, beta, psi: psiI, u: g.A, v: across, hu: g.halfL, hv: g.halfW };
    });
    // Light leaves each mirror with the sun's along-axis component reversed,
    // so it lands tan(lambda) * distance down the receiver. With polar axes
    // lambda is the declination: constant all day, so the receiver is slid
    // along its rail once in a while (a seasonal setting, like declination).
    const sa = dot(Sm, g.A), lam = Math.atan2(sa, Math.sqrt(Math.max(0, 1 - sa * sa)));
    const slide = g.polar ? -Math.tan(lam) * g.meanD : 0;
    const plate = Object.assign({}, g.plate, { P: madd(g.R0, g.A, slide) });
    return { alpha, psi, mirrors, slide, lam, plate, clamped: Math.abs(alpha / 2) > 60 * D2R };
  }


  /* ---------------- Modular chain: one identical module per mirror ---------------- */

  // Each module copies the sun frame in miniature. A "sun arm" of length a,
  // hinged at E, points away from the sun (hour shaft + season shaft, shared
  // by the whole row through couplings). A "target arm" of length a from the
  // same point E is aimed once at the receiver; the mirror pivots at its end
  // O = E + a*T. The mirror's rod slides through a bushing at the sun arm's
  // tip P = E - a*S, so O - P = a*(T + S): the rod is the bisector. Every
  // module is identical except for the target arm's aim, set on a ball head.
  function buildModular(c) {
    const P = c.point, n = c.n, m = c.m || 1, N = n * m, ys = c.lat >= 0 ? 1 : -1, ax = axes(c.lat), u = P.size / 0.5;
    const a = P.modA, rowSp = P.rowSpacing, depth = (m - 1) * rowSp;
    const recvH = Math.max(P.recvH, P.pivotH + 0.45 * (P.recvOff + depth));
    const recv = [0, -ys * P.recvOff, recvH];
    const r = rng(4321), mirrors = [];
    let maxDist = 0;
    for (let j = 0; j < m; j++) {
      for (let k = 0; k < n; k++) {
        const E = [(k - (n - 1) / 2) * P.spacing, ys * j * rowSp, P.pivotH - a];
        let T = unit(sub(recv, E)), O = E;
        for (let it = 0; it < 8; it++) { O = madd(E, T, a); T = unit(sub(recv, O)); }
        maxDist = Math.max(maxDist, len(sub(recv, O)));
        mirrors.push({ E, O, T, err: mul(inBall(r), c.tol / 1000), row: j, col: k });
      }
    }
    const nb = mirrors.map(mi => {
      const out = [];
      for (let j = Math.max(0, mi.row - 2); j <= Math.min(m - 1, mi.row + 2); j++)
        for (let k = Math.max(0, mi.col - 2); k <= Math.min(n - 1, mi.col + 2); k++)
          if (j !== mi.row || k !== mi.col) out.push(j * n + k);
      return out;
    });
    const recvSize = Math.max(P.recvSize, P.size + 0.012 * maxDist);
    const nP = unit(sub([0, ys * depth / 2, P.pivotH], recv));
    const sP = unit(sub(ax.e, mul(nP, dot(ax.e, nP))));
    // Module gearbox: hour wheel 0.9a below the hinge along the polar axis,
    // season collar on the axle linked to the sun arm (b along the arm, link l).
    return {
      kind: 'modular', pt: true, N, n, m, rowSp, depth, a, u, ax, ys, recv, recvH, mirrors, nb, half: P.size / 2,
      L: 0.9 * a, WR: 0.35 * a, b: 0.4 * a, l: 0.55 * a, rc: 0.07 * a,
      plate: { P: recv, n: nP, s: sP, t: cross(nP, sP), hs: recvSize / 2, ht: recvSize / 2, es: 1.5 * recvSize, et: 1.5 * recvSize }
    };
  }

  // Gimbal angles and the in-plane axes of a mirror with normal nrm (outer axis x, inner axis y).
  function gimbal(nrm, half) {
    const th2 = Math.asin(clamp(nrm[0], -1, 1)), th1 = Math.atan2(-nrm[1], nrm[2]);
    const c1 = Math.cos(th1), s1 = Math.sin(th1), c2 = Math.cos(th2), s2 = Math.sin(th2);
    return { th1, th2, u: [c2, s1 * s2, -c1 * s2], v: [0, c1, s1], hu: half, hv: half };
  }

  function hourDec(ax, S) {
    return { H: Math.atan2(-dot(S, ax.e), dot(S, ax.m)), dec: Math.asin(clamp(dot(S, ax.p), -1, 1)) };
  }

  function solveModular(g, Sm) {
    const { H, dec } = hourDec(g.ax, Sm);
    const x = g.b * Math.cos(dec) - g.rc, s = g.b * Math.sin(dec) + Math.sqrt(g.l * g.l - x * x);
    const mirrors = g.mirrors.map(mi => {
      const Q = add(madd(mi.E, Sm, -g.a), mi.err);   // sun arm tip: the bushing
      const nrm = unit(sub(mi.O, Q));
      return Object.assign({ O: mi.O, Q, n: nrm, c: mi.O, slide: len(sub(mi.O, Q)) }, gimbal(nrm, g.half));
    });
    return { mirrors, H, dec, collar: s, twist: 0, residual: 0, det: 1 };
  }

  /* ---------------- Fixed mirrors, moving receiver (line focus) ---------------- */

  // Mirror strips on polar-tilted axes, their centres on a circle in the plane
  // across the strips. Each strip is set once so that at solar noon its beam
  // hits the top of the circle. When the sun turns by angle alpha across the
  // strips, every beam turns by the same angle, so by the inscribed-angle
  // theorem they all still meet at one point of the same circle, 2*alpha
  // further round. The receiver rides on an arm pivoted at the circle's
  // centre that turns at a constant 30 degrees per hour. No mirror moves.
  function buildFixed(c) {
    const L = c.line, N = c.n, ax = axes(c.lat), u = L.width / 0.25;
    const A = ax.p, e = [1, 0, 0], uu = cross(e, A);
    const R = Math.max(L.circR, 0.55 * N * L.spacing);
    const Cc = madd([0, 0, L.pivotH], uu, R);
    const F0 = madd(Cc, uu, R);
    const r = rng(77), mirrors = [];
    for (let i = 0; i < N; i++) {
      const gam = (i - (N - 1) / 2) * L.spacing / R;
      const O = add(Cc, add(mul(e, R * Math.sin(gam)), mul(uu, -R * Math.cos(gam))));
      let nrm = unit(add(unit(sub(F0, O)), uu));
      const tilt = (r() * 2 - 1) * c.tol / 1000 / (L.width / 2);   // build error as a small mounting tilt
      nrm = unit(madd(nrm, cross(A, nrm), tilt));
      const beta = Math.atan2(dot(nrm, e), dot(nrm, uu));
      mirrors.push({ O, c: O, n: nrm, beta, gam, u: A, v: cross(A, nrm), hu: L.length / 2, hv: L.width / 2 });
    }
    return {
      kind: 'fixed', N, A, e, u: uu, scale: u, R, Cc, F0, ax, mirrors, halfL: L.length / 2, halfW: L.width / 2,
      plate: { hs: (L.length + 0.4 * u) / 2, ht: L.recvW / 2, es: 1.6 * u, et: 0.8 * u }
    };
  }

  function solveFixed(g, Sm) {
    const alpha = Math.atan2(dot(Sm, g.e), dot(Sm, g.u));
    const lim = 65 * D2R, al = clamp(alpha, -lim, lim);
    const th = -2 * al;                                     // receiver arm angle
    const dir = add(mul(g.u, Math.cos(th)), mul(g.e, Math.sin(th)));
    const F = madd(g.Cc, dir, g.R);
    let dSum = 0;
    g.mirrors.forEach(mi => { dSum += len(sub(F, mi.O)); });
    const sa = dot(Sm, g.A), lam = Math.atan2(sa, Math.sqrt(Math.max(0, 1 - sa * sa)));
    const slide = -Math.tan(lam) * dSum / g.N;
    const pn = mul(dir, -1), pt = cross(pn, g.A);
    const plate = Object.assign({}, g.plate, { P: madd(F, g.A, slide), n: pn, s: g.A, t: pt });
    return { alpha, arm: th, F, dir, slide, lam, plate, mirrors: g.mirrors, clamped: Math.abs(alpha) > lim };
  }

  /* ---------------- Common ---------------- */

  function build(c) { return ({ point: buildPoint, modular: buildModular, line: buildLine, fixed: buildFixed })[c.mode](c); }

  // The direction the drive is aimed at. Motor 1 follows the hour angle from a
  // clock. In point mode motor 2 sets the declination; it can be "stalled" on
  // an old date to show what that costs.
  function driveSun(c, s) {
    if ((c.mode === 'point' || c.mode === 'modular') && !c.point.declAuto) return sunDir(c.lat, s.H, declination(c.point.declDoy));
    return s.S;
  }

  function solve(g, Sm) { return ({ point: solvePoint, modular: solveModular, line: solveLine, fixed: solveFixed })[g.kind](g, Sm); }

  // Motor shaft angle in degrees.
  function motorAngle(g, sol, s) {
    if (g.kind === 'point' || g.kind === 'modular') return -s.H;
    return (g.kind === 'fixed' ? sol.arm : sol.psi) * R2D;
  }
  // Season motor (point focus): the crank arm's tilt from the equator plane, degrees.
  function motor2Angle(g, Sm) { return Math.asin(clamp(dot(Sm, g.ax.p), -1, 1)) * R2D; }

  function hitsQuad(X, dir, q) {
    const den = dot(dir, q.n);
    if (Math.abs(den) < 1e-12) return false;
    const t = dot(sub(q.c, X), q.n) / den;
    if (t <= 1e-6) return false;
    const w = sub(madd(X, dir, t), q.c);
    return Math.abs(dot(w, q.u)) <= q.hu && Math.abs(dot(w, q.v)) <= q.hv;
  }

  /*
   * Trace the field. Each mirror is cut into small cells; each cell is tested
   * for shading (sunlight blocked by a neighbour on the way in) and blocking
   * (reflection blocked on the way out), then its image is projected onto the
   * receiver plane and rasterised into a flux map (W/m2). The map is blurred
   * by the sun's disc plus mirror slope error.
   */
  function trace(c, g, sol, S, opt) {
    opt = opt || {};
    const pl = sol.plate || g.plate, nbs = opt.nbs || 96, nbt = opt.nbt || 96;
    const cells = g.N > 120 ? 4 : g.N > 40 ? 5 : 6;
    const pt = g.kind === 'point' || g.kind === 'modular';
    const nu = opt.nu || (pt ? cells : 12), nv = opt.nv || (pt ? cells : 3);
    const grid = new Float64Array(nbs * nbt), hitIdx = new Int32Array(nbs * nbt);
    const bs = 2 * pl.es / nbs, bt = 2 * pl.et / nbt, binA = bs * bt;
    const M = sol.mirrors, dni = c.dni, rho = c.rho;
    let pAvail = 0, pInc = 0, pShade = 0, pBlock = 0, pRef = 0, pLost = 0, distSum = 0, distW = 0;
    const per = [];
    const toPlate = (X, dir) => {
      const den = dot(dir, pl.n);
      const t = dot(sub(pl.P, X), pl.n) / den;
      const Y = madd(X, dir, t), w = sub(Y, pl.P);
      return { Y, s: dot(w, pl.s), t: dot(w, pl.t), dist: t };
    };
    for (let i = 0; i < M.length; i++) {
      const q = M[i], area = 4 * q.hu * q.hv;
      pAvail += dni * area;
      const cosI = dot(S, q.n);
      const info = { lit: cosI > 0, cosI, r: null, hit: null, corners: null, ds: NaN, dt: NaN, shade: 0, block: 0 };
      per.push(info);
      if (cosI <= 0) continue;
      const r = madd(mul(S, -1), q.n, 2 * cosI);
      info.r = r;
      pInc += dni * area * cosI;
      const den = dot(r, pl.n);
      const facing = den < -1e-9;
      if (facing) {
        const h = toPlate(q.c, r);
        info.hit = h.Y; info.ds = h.s; info.dt = h.t; info.dist = h.dist;
        info.corners = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([a, b]) =>
          toPlate(add(add(q.c, mul(q.u, a * q.hu)), mul(q.v, b * q.hv)), r).Y);
      }
      const nbr = g.nb ? g.nb[i] : [i - 3, i - 2, i - 1, i + 1, i + 2, i + 3].filter(j => j >= 0 && j < M.length);
      const cu = 2 * q.hu / nu, cv = 2 * q.hv / nv, cellA = cu * cv;
      const dp = dni * cosI * cellA;
      for (let a = 0; a < nu; a++) {
        for (let b = 0; b < nv; b++) {
          const ou = -q.hu + (a + 0.5) * cu, ov = -q.hv + (b + 0.5) * cv;
          const X = add(add(q.c, mul(q.u, ou)), mul(q.v, ov));
          let shaded = false, blocked = false;
          for (let k = 0; k < nbr.length && !shaded; k++) if (hitsQuad(X, S, M[nbr[k]])) shaded = true;
          if (shaded) { pShade += dp; info.shade++; continue; }
          for (let k = 0; k < nbr.length && !blocked; k++) if (hitsQuad(X, r, M[nbr[k]])) blocked = true;
          if (blocked) { pBlock += dp * rho; info.block++; continue; }
          pRef += dp * rho;
          if (!facing) { pLost += dp * rho; continue; }
          // Project the cell's corners to the receiver plane and rasterise.
          const pts = [[-0.5, -0.5], [0.5, -0.5], [0.5, 0.5], [-0.5, 0.5]].map(([du, dv]) => {
            const h = toPlate(add(add(X, mul(q.u, du * cu)), mul(q.v, dv * cv)), r);
            return [h.s, h.t, h.dist];
          });
          distSum += pts[0][2] * dp; distW += dp;
          let A2 = 0;
          for (let k = 0; k < 4; k++) {
            const p0 = pts[k], p1 = pts[(k + 1) % 4];
            A2 += p0[0] * p1[1] - p1[0] * p0[1];
          }
          const sg = Math.sign(A2) || 1;
          let i0 = Math.floor((Math.min(pts[0][0], pts[1][0], pts[2][0], pts[3][0]) + pl.es) / bs);
          let i1 = Math.floor((Math.max(pts[0][0], pts[1][0], pts[2][0], pts[3][0]) + pl.es) / bs);
          let j0 = Math.floor((Math.min(pts[0][1], pts[1][1], pts[2][1], pts[3][1]) + pl.et) / bt);
          let j1 = Math.floor((Math.max(pts[0][1], pts[1][1], pts[2][1], pts[3][1]) + pl.et) / bt);
          if (i1 < 0 || j1 < 0 || i0 >= nbs || j0 >= nbt) { pLost += dp * rho; continue; }
          // Energy-conserving: share the cell's power over the bins it covers.
          let covered = 0;
          i0 = Math.max(0, i0); j0 = Math.max(0, j0); i1 = Math.min(nbs - 1, i1); j1 = Math.min(nbt - 1, j1);
          for (let ii = i0; ii <= i1; ii++) {
            const sx = -pl.es + (ii + 0.5) * bs;
            for (let jj = j0; jj <= j1; jj++) {
              const ty = -pl.et + (jj + 0.5) * bt;
              let inside = true;
              for (let k = 0; k < 4 && inside; k++) {
                const p0 = pts[k], p1 = pts[(k + 1) % 4];
                if (sg * ((p1[0] - p0[0]) * (ty - p0[1]) - (p1[1] - p0[1]) * (sx - p0[0])) < 0) inside = false;
              }
              if (inside) hitIdx[covered++] = jj * nbs + ii;
            }
          }
          if (covered) {
            // Bins whose centres fall inside, scaled so their total is exactly dp*rho.
            const f = dp * rho / (covered * binA);
            for (let k = 0; k < covered; k++) grid[hitIdx[k]] += f;
          } else {
            const cs = (pts[0][0] + pts[2][0]) / 2, ct = (pts[0][1] + pts[2][1]) / 2;
            const ii = Math.floor((cs + pl.es) / bs), jj = Math.floor((ct + pl.et) / bt);
            if (ii >= 0 && jj >= 0 && ii < nbs && jj < nbt) grid[jj * nbs + ii] += dp * rho / binA;
          }
        }
      }
    }
    // Optical blur: sun disc (~2.3 mrad rms) plus twice the slope error.
    const meanDist = distW ? distSum / distW : 5;
    const sigma = Math.hypot(2.33e-3, 2 * c.slope * 1e-3) * meanDist;
    blur(grid, nbs, nbt, sigma / bs, sigma / bt);
    let pRecv = 0, peak = 0;
    for (let jj = 0; jj < nbt; jj++) {
      const ty = -pl.et + (jj + 0.5) * bt;
      for (let ii = 0; ii < nbs; ii++) {
        const sx = -pl.es + (ii + 0.5) * bs, f = grid[jj * nbs + ii];
        if (f > peak) peak = f;
        if (Math.abs(sx) <= pl.hs && Math.abs(ty) <= pl.ht) pRecv += f * binA;
      }
    }
    const aperture = 4 * pl.hs * pl.ht;
    return {
      grid, nbs, nbt, es: pl.es, et: pl.et, per, sigma,
      pAvail, pInc, pShade, pBlock, pRef, pRecv, peak, aperture,
      cosEff: pAvail ? pInc / pAvail : 0,
      sbLoss: pInc ? (pShade + pBlock / rho) / pInc : 0,
      intercept: pRef ? pRecv / pRef : 0,
      peakSuns: peak / dni, avgSuns: pRecv / (aperture * dni)
    };
  }

  function blur(g, nx, ny, sx, sy) {
    const pass = (n, m, s, idx) => {
      if (s < 0.35) return;
      const R = Math.ceil(3 * s), k = [];
      let sum = 0;
      for (let i = -R; i <= R; i++) { const w = Math.exp(-(i * i) / (2 * s * s)); k.push(w); sum += w; }
      for (let i = 0; i < k.length; i++) k[i] /= sum;
      const tmp = new Float64Array(n);
      for (let row = 0; row < m; row++) {
        for (let i = 0; i < n; i++) {
          let acc = 0;
          for (let j = -R; j <= R; j++) {
            const ii = i + j;
            if (ii >= 0 && ii < n) acc += g[idx(row, ii)] * k[j + R];
          }
          tmp[i] = acc;
        }
        for (let i = 0; i < n; i++) g[idx(row, i)] = tmp[i];
      }
    };
    pass(nx, ny, sx, (row, i) => row * nx + i);
    pass(ny, nx, sy, (col, j) => j * nx + col);
  }

  // Mirror angles through the day, for the chart.
  function dayCurves(c, g, steps) {
    const dec = declination(c.doy), dl = dayLength(c.lat, dec);
    const t0 = dl.rise + 0.25, t1 = dl.set - 0.25, out = { t: [], motor: [], mirrors: g.mirrors.map(() => []) };
    if (t1 <= t0) return out;
    steps = steps || 72;
    for (let k = 0; k <= steps; k++) {
      const hour = t0 + (t1 - t0) * k / steps, s = sun(c.lat, c.doy, hour);
      const sol = solve(g, driveSun(c, s));
      out.t.push(hour);
      out.motor.push(motorAngle(g, sol, s));
      sol.mirrors.forEach((m, i) => out.mirrors[i].push(g.kind === 'point' || g.kind === 'modular'
        ? Math.acos(clamp(m.n[2], -1, 1)) * R2D
        : m.beta * R2D));
    }
    return out;
  }

  return {
    D2R, R2D, DEFAULTS, PRESETS, config, declination, axes, sunDir, sun, dayLength,
    build, buildPoint, buildLine, buildModular, buildFixed, solve, solvePoint, solveLine, solveModular, solveFixed, hourDec, driveSun, motorAngle, motor2Angle,
    trace, dayCurves, vec: { add, sub, mul, madd, dot, cross, len, unit, rotv }
  };
});
