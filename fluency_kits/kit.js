// Shared code for fluency kits. Needs ../sam_the_spider/art.js loaded first
// (it provides sky, ground, sun, cloud, heart, sparkle, bubble, speech, panelSVG, iconSVG, applyColoring).

// People and shared objects (person, house, tree, arrow, label, ...) are in people.js.

// ---------- page renderers (one per template) ----------
function headerIcon(ST, w=58, h=44){ return `<svg viewBox="0 0 80 60" width="${w}" height="${h}">${ST.icon()}</svg>`; }

function renderLevel1(ST){
  document.title = ST.title + ' Level 1';
  const grid = document.getElementById('grid');
  ST.l1.panels.forEach(([fn, text], i) => {
    const d = document.createElement('div');
    d.className = 'panel' + (text ? '' : ' title');
    d.innerHTML = panelSVG(fn('L1p'+i), i) + (text ? `<div class="cap${text.length > 62 ? ' long' : ''}">${text}</div>` : '');
    grid.appendChild(d);
  });
  document.getElementById('cvc').innerHTML = ST.l1.cvc;
  document.getElementById('wbicon').innerHTML = `<svg viewBox="0 0 80 60" width="80" height="60">${ST.icon()}</svg>`;
  document.getElementById('cards').innerHTML = ST.l1.cards.map(([w, fn], i) => `<div class="card">${iconSVG(fn(), i)}<span>${w}</span></div>`).join('');
  document.getElementById('qs').innerHTML = ST.l1.questions.map(q => `<li>${q}</li>`).join('');
  if (location.hash === '#coloring') applyColoring('#page svg');
}

function renderLevel2(ST){
  document.title = ST.title + ' Level 2';
  document.querySelectorAll('.ttl').forEach(e => e.textContent = ST.title);
  document.querySelectorAll('.hicon').forEach(e => e.innerHTML = headerIcon(ST, 62, 46));
  const panels = ST.l2.panels;
  const add = (el, from, to) => { for (let i=from;i<to;i++){ const [fn, text] = panels[i];
    const d = document.createElement('div'); d.className = 'panel panelwrap';
    d.innerHTML = `<div class="num">${i+1}</div>` + panelSVG(fn('L2p'+i), i) + `<div class="cap${text.length > 80 ? ' long' : ''}">${text}</div>`;
    el.appendChild(d); } };
  add(document.getElementById('g1'), 0, 9);
  add(document.getElementById('g2'), 9, 12);
  document.getElementById('stretch').innerHTML = ST.l2.stretch.map(([w, syl]) => `<div class="sw"><b>${w}</b><span>${syl}</span></div>`).join('');
  document.getElementById('heart').innerHTML = ST.l2.heart.map(w => `<div class="sw"><b>${w}</b></div>`).join('');
  document.getElementById('qs').innerHTML = ST.l2.questions.map(q => `<li>${q}</li>`).join('');
  // passage must match the panels word for word
  const norm = t => t.replace(/\s+/g, ' ').trim();
  if (norm(ST.l2.lines.join(' ')) !== norm(panels.map(p => p[1]).join(' '))) document.body.insertAdjacentHTML('afterbegin', '<h1 style="color:red">PASSAGE MISMATCH</h1>');
  if (ST.l2.lines.length > 17) document.getElementById('passage').classList.add('tight');
  let total = 0;
  document.getElementById('passage').innerHTML = ST.l2.lines.map(l => { total += l.split(/\s+/).length; return `<tr><td>${l}</td><td class="c">${total}</td></tr>`; }).join('');
  if (location.hash === '#coloring') applyColoring('.sheet svg');
}

function renderWarmup(ST){
  document.title = ST.title + ' Word Warm-Up';
  const sep = w => w.split('|').join('<b>•</b>');
  document.getElementById('pyr').innerHTML = ST.warm.steps.map(([tag, words]) => `
    <div class="rowwrap"><div class="tag">${tag}</div>
      <div style="display:flex;justify-content:center"><div class="step">${words.map(w => `<span class="w">${sep(w)}</span>`).join('')}</div></div>
      <div class="checks"><span></span><span></span><span></span><span></span></div></div>`).join('');
  document.getElementById('phr').innerHTML = ST.warm.phrases.map(lines => `<div class="pp">${lines.map(l => `<div>${l}</div>`).join('')}</div>`).join('');
  document.getElementById('ex1').innerHTML = ST.warm.tap;
  document.getElementById('ex3').innerHTML = ST.warm.chunk;
  document.getElementById('powerlead').innerHTML = `✂ Cut out the cards. Read the word, clap the parts, and tell what it means. These words are in the big-kid story <i>${ST.original}</i>.`;
  document.getElementById('cards').innerHTML = ST.power.map(([w, syl, mean, from, art], i) => `
    <div class="card">${iconSVG(art(), i)}<div><div class="word">${w}</div><div class="syl">${syl}</div><div class="mean">${mean}</div><div class="from">${from}</div></div></div>`).join('');
  document.querySelectorAll('.hi').forEach(e => e.innerHTML = headerIcon(ST));
  applyColoring('svg');
}

function renderHome(ST){
  document.title = ST.title + ' Home Packet';
  document.querySelectorAll('.ttl').forEach(e => e.textContent = ST.title);
  document.querySelectorAll('[data-k]').forEach(e => { e.innerHTML = ST.home[e.dataset.k]; });
  document.getElementById('hq').innerHTML = ST.l2.questions.map((q, i) => `<div class="q">${i+1}. ${q}</div><div class="lines"><div></div><div></div></div>`).join('');
  document.querySelectorAll('.hi').forEach(e => e.innerHTML = headerIcon(ST, 56, 42));
  applyColoring('.hi svg');
}

// load the story named in ?s=... (its art file, then its data file)
const KIT = new URLSearchParams(location.search).get('s');
document.write(`<script src="art_${KIT}.js"><\/script><script src="${KIT}.js"><\/script>`);
