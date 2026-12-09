// Comic art for "Christmas Around the World" (week 2), ★ level. Each scene is the inside of a 312 x 170 SVG.
// Drawn in color, then turned into black-and-white line art by applyColoring() so students can color it.
// Needs ../sam_the_spider/art.js (sky, sun, cloud, gift, sparkle) and ../fluency_kits/people.js (person, house, label).

const XK = {
  sam: { skin:'#c68a5e', hair:'#2b1b0e', hairStyle:'curly', shirt:'#ff8c42', pants:'#33415c' },
  kim: { skin:'#e8b98f', hair:'#1b1008', hairStyle:'long',  shirt:'#e85d9a', pants:'#33415c', dress:true },
  ben: { skin:'#f2c9a0', hair:'#e0b04a', hairStyle:'short', shirt:'#4caf50', pants:'#3a8fc4' },
  tom: { skin:'#f5d0b0', hair:'#7a3b12', hairStyle:'short', shirt:'#3a8fc4', pants:'#444' },
  liv: { skin:'#f5d0b0', hair:'#b5651d', hairStyle:'pony',  shirt:'#8e5cc2', pants:'#33415c' },
  ana: { skin:'#f2c9a0', hair:'#6b3e1e', hairStyle:'bun',   shirt:'#2fa84f', pants:'#33415c' },
};
const xkid = (k, o) => person(Object.assign({}, XK[k], o));
const xmom = o => person(Object.assign({ skin:'#c68a5e', hair:'#2b1b0e', hairStyle:'bun', shirt:'#c0392b', dress:true }, o));
const xdad = o => person(Object.assign({ skin:'#e8b98f', hair:'#1b1008', shirt:'#3a8fc4', pants:'#555' }, o));

function star5(cx, cy, R, r, fill = '#ffd23f', stroke = '#b8901a', sw = 2){
  let d = '';
  for (let i = 0; i < 10; i++){ const a = -Math.PI/2 + i*Math.PI/5, rr = i % 2 ? r : R; d += (i ? 'L' : 'M') + f(cx + rr*Math.cos(a)) + ' ' + f(cy + rr*Math.sin(a)); }
  return `<path d="${d}Z" fill="${fill}" stroke="${stroke}" stroke-width="${sw}" stroke-linejoin="round"/>`;
}
function room(c = '#f7efe0'){ return `<rect width="312" height="170" fill="${c}"/><rect y="140" width="312" height="30" fill="#d8b98a"/><line x1="0" y1="140" x2="312" y2="140" stroke="#a88a5a" stroke-width="2"/>`; }
function xtree(x, y, s = 1){
  let o = '';
  for (const [ox, oy, c] of [[-14,-86,'#e8434b'],[12,-70,'#3a8fc4'],[-22,-52,'#ffd23f'],[20,-40,'#e8434b'],[-6,-30,'#3a8fc4'],[30,-24,'#ffd23f'],[-32,-22,'#e85d9a'],[4,-56,'#e85d9a']])
    o += `<circle cx="${ox}" cy="${oy}" r="4.5" fill="${c}" stroke="#333" stroke-width="1.2"/>`;
  return `<g transform="translate(${x} ${y}) scale(${s})"><rect x="-7" y="-16" width="14" height="16" fill="#8b5a2b" stroke="#5a3a1e" stroke-width="2"/>
    <path d="M0 -118 L-28 -82 H-15 L-38 -50 H-21 L-48 -16 H48 L21 -50 H38 L15 -82 H28 Z" fill="#2e8b57" stroke="#1d5e3a" stroke-width="2.5" stroke-linejoin="round"/>${o}${star5(0,-120,11,5)}</g>`;
}
function fireplace(x, y, s = 1, inside = ''){
  let bricks = '';
  for (let r = 0; r < 5; r++) for (let c = 0; c < 6; c++){
    const bx = -60 + c*20 + (r % 2 ? 10 : 0), by = -88 + r*18;
    if (bx > 50) continue;
    if (by > -66 && bx > -46 && bx < 30) continue;
    bricks += `<rect x="${bx}" y="${by}" width="20" height="18" fill="#c0634a" stroke="#7a3424" stroke-width="1.2"/>`;
  }
  return `<g transform="translate(${x} ${y}) scale(${s})"><rect x="-60" y="-88" width="120" height="88" fill="#c0634a" stroke="#7a3424" stroke-width="2"/>${bricks}
    <rect x="-70" y="-98" width="140" height="12" rx="2" fill="#8b5a2b" stroke="#5a3a1e" stroke-width="2"/>
    <path d="M-38 0 V-46 Q -38 -64 -20 -64 H20 Q 38 -64 38 -46 V0 Z" fill="#3b3b3b" stroke="#222" stroke-width="2"/>${inside}</g>`;
}
function flames(x, y, s = 1){
  return `<g transform="translate(${x} ${y}) scale(${s})"><path d="M-22 0 Q -26 -22 -12 -34 Q -12 -20 -4 -18 Q -6 -38 8 -48 Q 6 -28 16 -24 Q 18 -34 24 -36 Q 30 -16 22 0 Z" fill="#ff8c1a" stroke="#c4500a" stroke-width="2" stroke-linejoin="round"/>
    <path d="M-10 0 Q -12 -14 -2 -22 Q 0 -12 6 -12 Q 8 -20 12 -22 Q 16 -8 10 0 Z" fill="#ffd23f" stroke="#d1a21c" stroke-width="1.5"/></g>`;
}
function logPiece(x, y, w = 60, h = 16){
  return `<rect x="${x - w/2}" y="${y - h}" width="${w}" height="${h}" rx="7" fill="#9a6232" stroke="#5a3a1e" stroke-width="2"/><ellipse cx="${x + w/2 - 4}" cy="${y - h/2}" rx="6" ry="${h/2}" fill="#d9a066" stroke="#5a3a1e" stroke-width="2"/><path d="M${x + w/2 - 7} ${y - h/2} a 3 3 0 1 1 3 3" fill="none" stroke="#5a3a1e" stroke-width="1.2"/>`;
}
function stocking(x, y, s = 1, c = '#d62828'){
  return `<g transform="translate(${x} ${y}) scale(${s})"><path d="M-8 0 V30 Q -8 42 4 42 H18 Q 26 42 26 34 Q 26 28 16 26 H8 V0 Z" fill="${c}" stroke="#7a1f16" stroke-width="2" stroke-linejoin="round"/><rect x="-11" y="-4" width="22" height="10" rx="3" fill="#fff" stroke="#999" stroke-width="1.5"/></g>`;
}
function table(x, y, w = 120){
  return `<rect x="${x - w/2}" y="${y}" width="${w}" height="8" rx="2" fill="#a0703c" stroke="#5a3a1e" stroke-width="2"/><rect x="${x - w/2 + 8}" y="${y + 8}" width="7" height="${140 - y - 8 + 6}" fill="#a0703c" stroke="#5a3a1e" stroke-width="1.5"/><rect x="${x + w/2 - 15}" y="${y + 8}" width="7" height="${140 - y - 8 + 6}" fill="#a0703c" stroke="#5a3a1e" stroke-width="1.5"/>`;
}
function milk(x, y){ return `<path d="M${x - 9} ${y - 30} H${x + 9} L${x + 7} ${y} H${x - 7} Z" fill="#fff" stroke="#777" stroke-width="2"/><path d="M${x - 8} ${y - 22} H${x + 8}" stroke="#bbb" stroke-width="1.5"/>`; }
function cookies(x, y){
  let c = `<ellipse cx="${x}" cy="${y - 3}" rx="28" ry="6" fill="#fff" stroke="#888" stroke-width="2"/>`;
  for (const [dx, dy] of [[-12,-9],[2,-11],[14,-8],[-4,-17],[9,-19]]) c += `<circle cx="${x + dx}" cy="${y + dy}" r="7" fill="#d9a066" stroke="#8b5a2b" stroke-width="1.5"/><circle cx="${x + dx - 2}" cy="${y + dy - 1}" r="1.3" fill="#5a3a1e"/><circle cx="${x + dx + 2}" cy="${y + dy + 2}" r="1.3" fill="#5a3a1e"/>`;
  return c;
}
function candle(x, y, h = 30, c = '#e8434b'){
  return `<rect x="${x - 5}" y="${y - h}" width="10" height="${h}" fill="${c}" stroke="#7a1f16" stroke-width="1.5"/><path d="M${x} ${y - h - 14} q -6 8 0 12 q 6 -4 0 -12 Z" fill="#ffb627" stroke="#e07b00" stroke-width="1.2"/>`;
}
function logCake(x, y, s = 1){
  return `<g transform="translate(${x} ${y}) scale(${s})"><ellipse cx="0" cy="0" rx="70" ry="10" fill="#fff" stroke="#888" stroke-width="2"/>
    <rect x="-56" y="-40" width="104" height="38" rx="16" fill="#7a4a24" stroke="#4a2a10" stroke-width="2.5"/>
    <path d="M-46 -30 Q -20 -26 0 -32 Q 20 -36 40 -28 M-48 -16 Q -16 -12 10 -18 Q 30 -20 44 -14" fill="none" stroke="#4a2a10" stroke-width="1.8"/>
    <ellipse cx="48" cy="-21" rx="12" ry="19" fill="#a8703c" stroke="#4a2a10" stroke-width="2.5"/><path d="M48 -21 m -2 0 a 3 3 0 1 1 4 3 a 6 6 0 1 1 -8 -7 a 9 9 0 1 1 12 11" fill="none" stroke="#4a2a10" stroke-width="1.5"/>
    <path d="M-20 -40 q -10 -10 -18 -4 q 6 2 4 8 q 8 -2 14 -4 Z M-20 -40 q 10 -10 18 -4 q -6 2 -4 8 q -8 -2 -14 -4 Z" fill="#2fa84f" stroke="#1d6b33" stroke-width="1.5"/>
    <circle cx="-23" cy="-43" r="3.5" fill="#e8434b" stroke="#8f1515" stroke-width="1"/><circle cx="-17" cy="-43" r="3.5" fill="#e8434b" stroke="#8f1515" stroke-width="1"/></g>`;
}
function parol(x, y, s = 1){
  let t = '';
  for (const dx of [-12, 0, 12]) t += `<path d="M${dx} 30 q 6 12 0 24 q -6 12 0 24" fill="none" stroke="#e8434b" stroke-width="3"/>`;
  return `<g transform="translate(${x} ${y}) scale(${s})">${t}${star5(0, 0, 48, 22, '#ffd23f', '#b8901a', 3)}${star5(0, 2, 24, 11, '#e8434b', '#8f1515', 2)}<circle cx="0" cy="2" r="5" fill="#fff" stroke="#b8901a" stroke-width="1.5"/></g>`;
}
function bamboo(x, y1, y2){
  let s = `<rect x="${x - 4}" y="${y1}" width="8" height="${y2 - y1}" fill="#c9b458" stroke="#7d6d24" stroke-width="2"/>`;
  for (let y = y1 + 18; y < y2; y += 22) s += `<line x1="${x - 4}" y1="${y}" x2="${x + 4}" y2="${y}" stroke="#7d6d24" stroke-width="2"/>`;
  return s;
}
function night(){
  let s = `<rect width="312" height="170" fill="#1f2a52"/><circle cx="270" cy="30" r="14" fill="#fff6c9" stroke="#c9b458" stroke-width="2"/><circle cx="276" cy="26" r="12" fill="#1f2a52"/>`;
  for (const [x, y] of [[30,24],[70,14],[120,30],[200,18],[240,50],[160,10],[20,70]]) s += sparkle(x, y, 0.45, '#fff6c9');
  return s + `<rect y="140" width="312" height="30" fill="#4a6b3a"/><line x1="0" y1="140" x2="312" y2="140" stroke="#2f4a24" stroke-width="2"/>`;
}
function beach(id){
  let w = '';
  for (let x = 0; x < 312; x += 26) w += `<path d="M${x} 98 q 6.5 -6 13 0 q 6.5 6 13 0" fill="none" stroke="#fff" stroke-width="2"/>`;
  return sky(312, 170, id) + sun(268, 32, 18) + cloud(70, 34, 0.8) +
    `<rect y="92" width="312" height="40" fill="#3aa0d8"/>${w}<path d="M0 124 Q 80 114 160 122 T 312 120 V170 H0 Z" fill="#f3d9a4" stroke="#c9a96a" stroke-width="2"/>`;
}
function umbrella(x, y){
  return `<line x1="${x}" y1="${y}" x2="${x + 10}" y2="${y - 84}" stroke="#555" stroke-width="3"/><path d="M${x - 40} ${y - 74} Q ${x + 8} ${y - 122} ${x + 58} ${y - 90} Z" fill="#e8434b" stroke="#8f1515" stroke-width="2" stroke-linejoin="round"/><path d="M${x + 10} ${y - 84} L ${x - 6} ${y - 98} M${x + 10} ${y - 84} L ${x + 30} ${y - 104}" stroke="#8f1515" stroke-width="1.5"/>`;
}
function fishDish(x, y, s = 1){
  return `<g transform="translate(${x} ${y}) scale(${s})"><ellipse cx="0" cy="0" rx="40" ry="10" fill="#fff" stroke="#888" stroke-width="2"/>
    <path d="M-26 -8 Q -6 -26 16 -8 Q -6 8 -26 -8 Z" fill="#ff9f5a" stroke="#c4500a" stroke-width="2"/><path d="M16 -8 L30 -18 L28 -8 L30 2 Z" fill="#ff9f5a" stroke="#c4500a" stroke-width="2" stroke-linejoin="round"/><circle cx="-18" cy="-10" r="1.8" fill="#111"/>
    <path d="M-30 -2 q 6 -4 10 0 M-6 -1 q 4 -3 8 0" fill="none" stroke="#2fa84f" stroke-width="2"/></g>`;
}
function note(x, y, s = 1){ return `<g transform="translate(${x} ${y}) scale(${s})"><ellipse cx="0" cy="0" rx="6" ry="4.5" fill="#111" transform="rotate(-20)"/><line x1="5" y1="-2" x2="5" y2="-24" stroke="#111" stroke-width="2.5"/><path d="M5 -24 q 10 4 8 14" fill="none" stroke="#111" stroke-width="2.5"/></g>`; }
function mug(x, y, c = '#e8434b'){
  return `<path d="M${x + 12} ${y - 22} q 12 0 12 9 q 0 9 -12 9" fill="none" stroke="#7a1f16" stroke-width="3"/><rect x="${x - 13}" y="${y - 28}" width="26" height="28" rx="4" fill="${c}" stroke="#7a1f16" stroke-width="2"/><ellipse cx="${x}" cy="${y - 27}" rx="11" ry="3" fill="#7a4a24" stroke="#4a2a10" stroke-width="1.2"/>
    <path d="M${x - 5} ${y - 34} q -5 -7 0 -13 q 5 -6 0 -12 M${x + 5} ${y - 34} q -5 -7 0 -13 q 5 -6 0 -12" fill="none" stroke="#999" stroke-width="2" stroke-linecap="round"/>`;
}
function wave(y){
  let d = `M0 ${y}`;
  for (let x = 0; x < 312; x += 26) d += ` q 6.5 -7 13 0 q 6.5 7 13 0`;
  return `<path d="${d} V170 H0 Z" fill="#3aa0d8" stroke="#1f6f9f" stroke-width="2"/>`;
}

const COMIC = {
  intro: () => room('#f3e6f7') + xtree(156, 146, 1) + gift(98, 144, 0.7) + gift(214, 144, 0.6) +
    xkid('sam', { x: 50, y: 160, s: 0.9, arms: 'cheer', mood: 'excited' }) + xkid('ana', { x: 266, y: 160, s: 0.9, arms: 'wave', armsL: 'down', mood: 'excited' }),

  sock: () => room() + fireplace(170, 140, 0.95, flames(0, 0, 0.8)) +
    stocking(128, 50, 0.85) + stocking(166, 50, 0.85, '#2fa84f') + stocking(206, 50, 0.85, '#3a8fc4') +
    xkid('sam', { x: 62, y: 162, s: 0.85, arms: 'point', mood: 'excited' }) + xmom({ x: 266, y: 162, s: 0.95, arms: 'wave', armsL: 'down' }),

  snack: () => room('#eaf3fb') + xtree(268, 146, 0.95) + table(140, 104, 130) + milk(116, 104) + cookies(160, 104) +
    `<rect x="186" y="80" width="30" height="22" fill="#fff" stroke="#777" stroke-width="1.5" transform="rotate(-6 200 90)"/><path d="M190 88 h20 M190 94 h14" stroke="#999" stroke-width="1.5" transform="rotate(-6 200 90)"/>` +
    xkid('sam', { x: 48, y: 162, s: 0.85, arms: 'front', mood: 'happy' }),

  yule: () => room('#f6eee0') + fireplace(118, 140, 1.05, logPiece(0, 0, 62, 18) + flames(0, -16, 0.75)) +
    candle(56, 37, 26) + candle(118, 37, 32, '#ffd23f') + candle(180, 37, 26) +
    xkid('liv', { x: 246, y: 162, s: 0.85, arms: 'point', armsL: 'down', mood: 'excited' }) + xdad({ x: 290, y: 162, s: 0.95, arms: 'down' }),

  logcake: () => room('#f6eee0') + table(156, 108, 210) + logCake(150, 106, 0.95) +
    xkid('liv', { x: 34, y: 162, s: 0.85, arms: 'cheer', mood: 'excited' }) + xkid('tom', { x: 284, y: 162, s: 0.85, arms: 'cheer', mood: 'excited' }),

  parol: () => night() + bamboo(200, 70, 160) + parol(200, 56, 0.8) +
    xkid('kim', { x: 96, y: 160, s: 0.85, arms: 'point', mood: 'excited' }) + xdad({ x: 48, y: 160, s: 0.95, arms: 'wave', armsL: 'down' }),

  allnight: () => night() + parol(252, 60, 0.6) + bamboo(252, 84, 160) +
    xkid('kim', { x: 54, y: 160, s: 0.8, arms: 'cheer', mood: 'excited' }) + xkid('sam', { x: 118, y: 160, s: 0.8, arms: 'cheer', mood: 'excited' }) + xkid('ana', { x: 182, y: 160, s: 0.8, arms: 'wave', armsL: 'down', mood: 'excited' }),

  sand: () => beach('b1') + umbrella(70, 150) +
    xmom({ x: 196, y: 162, s: 0.9, arms: 'wave', armsL: 'down', skin: '#8d5a3b', shirt: '#ff8c42' }) + xkid('ben', { x: 248, y: 162, s: 0.8, arms: 'cheer', mood: 'excited' }),

  swim: () => beach('b2') + xkid('ben', { x: 84, y: 190, s: 0.85, arms: 'cheer', mood: 'excited' }) + wave(128) +
    `<path d="M166 170 Q 176 128 232 124 Q 284 122 312 124 V170 Z" fill="#f3d9a4" stroke="#c9a96a" stroke-width="2"/>` + fishDish(244, 150, 0.85),

  sing: () => sky(312, 170, 'it') + `<rect y="140" width="312" height="30" fill="#bfbfbf"/>` + house(240, 140, 1.5, '#f0c27a') +
    person({ x: 240, y: 140, s: 0.55, skin: '#e8b98f', hair: '#999', shirt: '#555', arms: 'wave', armsL: 'down' }) +
    xkid('tom', { x: 64, y: 162, s: 0.85, arms: 'front', mood: 'talk' }) + xkid('liv', { x: 124, y: 162, s: 0.85, arms: 'front', mood: 'talk' }) +
    note(92, 40) + note(150, 30, 0.8) + note(40, 46, 0.7),

  cocoa: () => room('#f7efe0') + table(156, 108, 150) + mug(128, 108) + mug(186, 108, '#3a8fc4') +
    xkid('tom', { x: 46, y: 162, s: 0.85, arms: 'front', mood: 'happy' }) + xkid('liv', { x: 270, y: 162, s: 0.85, arms: 'front', mood: 'excited' }),
};
