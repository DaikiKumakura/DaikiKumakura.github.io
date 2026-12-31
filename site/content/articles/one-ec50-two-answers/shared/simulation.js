// Numerical companion to One EC50, two answers. Concentrations in nM, time in days.
(() => {
  'use strict';
  const byId = id => document.getElementById(id);
  const film = byId('section-film');
  const play = byId('section-play');
  const still = film.src;
  play.hidden = false;
  play.onclick = () => {
    const start = film.src === still;
    film.src = start ? new URL('section5.gif', still).href : still;
    play.textContent = start ? 'Stop and show day 7' : 'Play 21 days';
  };

  const g = ec50Tissue;
  const n = g.section.length, dt = 0.125, steps = 21 / dt;
  const half = 3.4 * (70 / 3) ** 0.15;
  const E = 0.168, K = 0.165;
  // A change in c affects pharmacodynamics only. Cache both exposure histories.
  function solve(masked) {
    let m = new Float64Array(n), a = new Float64Array(n);
    let m1 = m.slice(), a1 = a.slice();
    const active = new Float64Array(steps * n);
    const ratio = new Float64Array(steps * n);
    const lambda = Math.LN2 / half * (masked ? 1 : 6 / 1.3);
    for (let t = 0; t < steps; ++t) {
      const plasma = 62.5 * Math.exp(-lambda * (t + 0.5) * dt);
      for (let j = 0; j < n; ++j) {
        let dm = 0, da = 0;
        for (let p = g.offset[j]; p < g.offset[j + 1]; ++p) {
          dm -= g.rate[p] * m[g.index[p]];
          da -= g.rate[p] * a[g.index[p]];
        }
        const entry = g.entry[j] * plasma, flux = g.cut[j] * m[j];
        m1[j] = m[j] + dt * ((masked ? entry : 0) - m[j] - flux + dm);
        a1[j] = a[j] + dt * ((masked ? 0 : entry) - a[j] + flux + da);
        ratio[t * n + j] = m1[j] / K;
        active[t * n + j] = a1[j];
      }
      [m, m1] = [m1, m];
      [a, a1] = [a1, a];
    }
    return c => {
      const means = new Float64Array(17);
      for (let j = 0; j < n; ++j) {
        let sum = 0;
        for (let p = j; p < active.length; p += n) {
          sum += active[p] / (active[p] + E * (1 + c * ratio[p]));
        }
        means[g.section[j]] += g.weight[j] * sum / steps;
      }
      for (let i = 1; i <= 16; ++i) means[0] += means[i] / 16;
      return means;
    };
  }
  const open = solve(false)(0), masked = solve(true);
  const slider = byId('competition'), section = byId('section-choice');
  for (let i = 1; i <= 16; ++i) section.add(new Option('Section ' + i, i));
  const update = () => {
    const c = slider.valueAsNumber / 100;
    const i = Number(section.value), m = masked(c)[i], u = open[i];
    byId('strength').textContent = c.toFixed(2);
    slider.setAttribute('aria-valuetext', c.toFixed(2));
    byId('well').textContent = (1 / (2 + 4 * c)).toFixed(3);
    byId('masked').textContent = m.toFixed(3);
    byId('unmasked').textContent = u.toFixed(3);
    byId('m-bar').style.width = 100 * m + '%';
    byId('u-bar').style.width = 100 * u + '%';
    const delta = m - u;
    byId('difference').textContent = (delta >= 0 ? '+' : '−') + Math.abs(delta).toFixed(4);
    byId('higher').textContent = Math.abs(delta) < 0.00005 ? 'Nearly equal' :
      (delta > 0 ? 'Masked higher' : 'Unmasked higher');
  };
  slider.oninput = section.onchange = update;
  byId('reset-model').onclick = () => { slider.value = 100; section.value = 0; update(); };
  update();
  byId('model-panel').hidden = false;
})();
