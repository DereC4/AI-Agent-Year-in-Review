import json

HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Antigravity Wrapped {{YEAR}}</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{background:#09090b;color:#fff;font-family:system-ui,-apple-system,sans-serif;height:100vh;display:grid;place-items:center;overflow:hidden;user-select:none}
.deck{position:relative;width:min(480px,96vw);height:min(860px,94vh);border-radius:24px;overflow:hidden;box-shadow:0 24px 80px #000a;background:#111}
.bars{position:absolute;top:14px;left:14px;right:82px;display:flex;gap:4px;z-index:20}
.bar{flex:1;height:3px;background:#fff3;border-radius:2px;overflow:hidden}
.bar i{display:block;height:100%;width:0;background:#fff}
.bar.done i{width:100%}
.bar.on i{animation:prog 6s linear forwards}
.deck.paused .bar.on i{animation-play-state:paused}
@keyframes prog{from{width:0}to{width:100%}}
.ctrl{position:absolute;top:8px;right:12px;z-index:20;display:flex;gap:6px}
.ctrl button{background:#0005;border:1px solid #fff3;color:#fff;width:26px;height:26px;border-radius:50%;font-size:10px;cursor:pointer;display:grid;place-items:center}
.slide{position:absolute;inset:0;padding:56px 32px 38px;display:none;flex-direction:column;justify-content:center;gap:16px;animation:in .35s ease}
.slide.on{display:flex}
@keyframes in{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.tag{font-size:11px;letter-spacing:.15em;text-transform:uppercase;opacity:.78;font-weight:700}
h1{font-size:38px;line-height:1.05;font-weight:900;letter-spacing:-.03em}
h2{font-size:27px;line-height:1.12;font-weight:800;letter-spacing:-.02em}
.big{font-size:62px;font-weight:900;line-height:1;letter-spacing:-.04em}
.sub{font-size:14px;line-height:1.45;opacity:.88}
.list{display:flex;flex-direction:column;gap:8px;margin-top:4px}
.row{display:flex;align-items:center;gap:10px;font-size:13px;font-weight:600}
.row span:first-child{width:110px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.track{flex:1;height:9px;background:#fff2;border-radius:99px;overflow:hidden}
.fill{height:100%;background:#fff;border-radius:99px;transform-origin:left}
.slide.on .fill{animation:grow .6s cubic-bezier(.2,.8,.2,1) both}
@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.hrs{display:flex;align-items:flex-end;gap:3px;height:78px;padding-top:6px}
.hrs div,.wk div{flex:1;background:#fff4;border-radius:3px 3px 0 0;min-height:4px}
.hrs div.pk,.wk div.pk{background:#1DB954}
.wk{display:flex;align-items:flex-end;gap:6px;height:40px}
.wk-lbl{display:flex;gap:6px;font-size:10px;opacity:.65;text-align:center}
.wk-lbl span{flex:1}
.hm{display:grid;grid-template-columns:repeat(auto-fill,minmax(16px,1fr));gap:4px}
.hm i{display:block;aspect-ratio:1;border-radius:4px;background:#1DB954}
.chips{display:flex;flex-wrap:wrap;gap:7px}
.chip{background:#fff2;padding:6px 11px;border-radius:99px;font-size:12px;font-weight:700}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:9px}
.card{background:#0004;border:1px solid #fff2;border-radius:14px;padding:12px}
.card b{display:block;font-size:21px;font-weight:900}
.card small{font-size:11px;opacity:.75}
.quiz{display:flex;flex-direction:column;gap:8px;position:relative;z-index:20}
.qbtn{background:#0005;border:1px solid #fff3;color:#fff;padding:12px 14px;border-radius:12px;font-size:14px;font-weight:700;text-align:left;cursor:pointer;transition:transform .18s,background .25s,border-color .25s}
.qbtn:active{transform:scale(.97)}
.qbtn.ok{background:#1DB954;color:#000;border-color:#1DB954;animation:pop .35s ease}
.qbtn.no{background:#ef444444;border-color:#ef4444;animation:shake .35s ease}
@keyframes pop{0%{transform:scale(1)}45%{transform:scale(1.04)}100%{transform:scale(1)}}
@keyframes shake{0%,100%{transform:translateX(0)}25%{transform:translateX(-6px)}75%{transform:translateX(6px)}}
.quote{background:#0004;border-left:3px solid #1DB954;padding:10px 12px;border-radius:8px;font-size:13px;line-height:1.4;opacity:.92}
.btn{position:relative;z-index:20;background:#fff;color:#000;border:0;padding:9px 14px;border-radius:99px;font-weight:800;font-size:12px;white-space:nowrap;cursor:pointer}
.btns{display:flex;flex-wrap:wrap;gap:8px;margin-top:4px;align-items:center}
.sw{display:flex;gap:6px;margin-left:auto;position:relative;z-index:20}
.sw i{width:20px;height:20px;border-radius:50%;border:2px solid #fff6;cursor:pointer;display:block}
.nav{position:absolute;inset:0;display:flex;z-index:10}
.nav div{flex:1;cursor:pointer}
.hint{position:absolute;bottom:10px;left:0;right:0;text-align:center;font-size:11px;opacity:.55;z-index:12;pointer-events:none}
canvas{position:absolute;inset:0;pointer-events:none;z-index:15}
.g0{background:radial-gradient(circle at 20% 20%,#1DB954,#0d3b26 60%,#09090b)}
.g1{background:radial-gradient(circle at 80% 15%,#0ea5e9,#0c4a6e 65%,#09090b)}
.g2{background:radial-gradient(circle at 25% 75%,#a855f7,#3b0764 65%,#09090b)}
.g3{background:radial-gradient(circle at 80% 15%,#6366f1,#1e1b4b 65%,#09090b)}
.g4{background:radial-gradient(circle at 20% 80%,#8b5cf6,#3b0764 65%,#09090b)}
.g5{background:radial-gradient(circle at 80% 25%,#ec4899,#500724 65%,#09090b)}
.g6{background:radial-gradient(circle at 80% 75%,#f59e0b,#451a03 65%,#09090b)}
.g7{background:radial-gradient(circle at 30% 30%,#06b6d4,#083344 65%,#09090b)}
.g8{background:radial-gradient(circle at 70% 20%,#f43f5e,#4c0519 65%,#09090b)}
.g9{background:linear-gradient(155deg,#1DB954 0%,#121212 48%,#8b5cf6 100%)}
.g10{background:linear-gradient(155deg,#1DB954 0%,#121212 48%,#8b5cf6 100%)}
@media print{body{background:#fff}.deck{box-shadow:none;width:420px;height:760px;-webkit-print-color-adjust:exact;print-color-adjust:exact}.bars,.ctrl,.hint,.btns{display:none}}
</style>
</head>
<body>
<div class="deck" id="deck">
  <div class="bars" id="bars"></div>
  <div class="ctrl"><button id="mute" title="Sound (M)">🔊</button><button id="pause" title="Pause (Space/P)">❚❚</button></div>
  <canvas id="fx"></canvas>
  <div class="nav"><div id="prev"></div><div id="next"></div></div>
  <div class="hint">Tap left / right · Space/P pause</div>
</div>
<script>
const D = {{DATA}};
const fmt = n => Number(n).toLocaleString();
const hr = h => (h % 12 || 12) + (h < 12 ? " AM" : " PM");
const maxTool = Math.max(1, D.top_tools[0]?.[1] || 1);
const maxAi = Math.max(1, D.by_ai[0]?.[1] || 1);
const maxExt = Math.max(1, D.top_exts[0]?.[1] || 1);
const maxMo = Math.max(1, ...D.months.map(([,v]) => v));
const maxHr = Math.max(1, ...D.hours);
const maxWk = Math.max(1, ...D.weekdays);
const maxDay = Math.max(1, ...D.daily.map(([,v]) => v));
const pkWk = D.weekdays.indexOf(maxWk);
const wDays = ["M","T","W","T","F","S","S"];
const persona = D.night_pct >= 20 ? "Night-Owl Modsmith" : "Daylight Builder";
const qOpts = [Math.max(1, Math.round(D.est_hours * .5)), D.est_hours, Math.round(D.est_hours * 1.7)];
const slides = [
  `<div class="tag">Antigravity Wrapped · ${D.year}</div>
   <h1>Your year in the agent seat.</h1>
   <div class="big" data-n="${D.total_convos}">0</div>
   <p class="sub">conversations from <b>${D.first_date}</b> to <b>${D.last_date}</b> · <b>${D.streak}-day</b> logged streak.</p>`,
  `<div class="tag">Your AI lineup</div>
   <h2>Top AI: ${D.by_ai[0]?.[0] || "Antigravity"}</h2>
   <div class="list">${D.by_ai.map(([ai,c,p]) => `<div class="row"><span>${ai}</span><div class="track"><div class="fill" style="width:${Math.round(100*c/maxAi)}%"></div></div><span>${fmt(c)} · ${fmt(p)}p</span></div>`).join("")}</div>
   <p class="sub">${D.by_ai.length > 1 ? `<b>${D.crossovers}</b> crossover days using multiple AIs.` : "Solo driver · pass <code>--zip</code> or install Claude/Codex/Gemini CLI to blend more AIs."}</p>`,
  `<div class="tag">Month by month</div>
   <h2>Peak month: ${D.months.reduce((a,b)=>b[1]>a[1]?b:a,["N/A",0])[0]}</h2>
   <div class="list">${D.months.map(([m,v]) => `<div class="row"><span>${m} ${D.year}</span><div class="track"><div class="fill" style="width:${Math.round(100*v/maxMo)}%"></div></div><span>${fmt(v)}</span></div>`).join("")}</div>`,
  `<div class="tag">Quick quiz</div>
   <h2>How many active hours did you log?</h2>
   <div class="quiz" id="quiz">${qOpts.map(v => `<button class="qbtn" data-v="${v}">${v} hours</button>`).join("")}</div>
   <p class="sub" id="qres">Tap a guess before revealing.</p>`,
  `<div class="tag">Agent brainpower & cost</div>
   <div class="big" data-n="${D.tokens_k}" data-suf="K">0</div>
   <h2>tokens · ~$${D.api_cost} API value</h2>
   <div class="grid">
     <div class="card"><b>${D.in_kb} KB</b><small>Your prompts</small></div>
     <div class="card"><b>${D.out_kb} KB</b><small>Agent replies</small></div>
     <div class="card"><b>${D.think_kb} KB</b><small>Hidden reasoning</small></div>
     <div class="card"><b>${D.artifacts}</b><small>Artifacts built</small></div>
   </div>`,
  `<div class="tag">Top toolkit</div>
   <h2>${fmt(D.tool_calls)} tool calls</h2>
   <div class="list">${D.top_tools.map(([k,v]) => `<div class="row"><span>${k}</span><div class="track"><div class="fill" style="width:${Math.round(100*v/maxTool)}%"></div></div><span>${fmt(v)}</span></div>`).join("")}</div>`,
  `<div class="tag">Language & terminal DNA</div>
   <h2>What you built & ran</h2>
   <div class="list">${D.top_exts.map(([k,v]) => `<div class="row"><span>${k}</span><div class="track"><div class="fill" style="width:${Math.round(100*v/maxExt)}%"></div></div><span>${fmt(v)}</span></div>`).join("")}</div>
   <div class="chips">${D.top_cmds.map(([c,v]) => `<span class="chip">${c} · ${v}</span>`).join("")}</div>`,
  `<div class="tag">Clock & grind</div>
   <h2>Peak: ${hr(D.peak_hour)} · ${["Mon","Tue","Wed","Thu","Fri","Sat","Sun"][pkWk]}</h2>
   <div class="hrs">${D.hours.map((v,i) => `<div class="${i===D.peak_hour?"pk":""}" style="height:${Math.max(5,Math.round(100*v/maxHr))}%" title="${hr(i)}: ${v}"></div>`).join("")}</div>
   <div class="wk">${D.weekdays.map((v,i) => `<div class="${i===pkWk?"pk":""}" style="height:${Math.max(8,Math.round(100*v/maxWk))}%"></div>`).join("")}</div>
   <div class="wk-lbl">${wDays.map(d => `<span>${d}</span>`).join("")}</div>
   <div class="hm">${D.daily.map(([d,v]) => `<i style="opacity:${(0.2 + 0.8 * v / maxDay).toFixed(2)}" title="${d}: ${v} steps"></i>`).join("")}</div>
   <p class="sub"><b>${D.night_pct}%</b> 12–5 AM · <b>${D.turns_per_prompt}×</b> turns/prompt · <b>${D.err_pct}%</b> error rate</p>`,
  `<div class="tag">AIs hiring AIs</div>
   <h2>Delegation & background ops</h2>
   <div class="grid">${D.delegations.map(([k,v]) => `<div class="card"><b>${fmt(v)}</b><small>${k}</small></div>`).join("")}</div>
   <p class="sub">Top words: ${D.top_words.slice(0,5).map(([w]) => w).join(" · ")}</p>`,
  `<div class="tag">The receipts</div>
   <h2>First logged · ${D.first_prompt[0]}</h2>
   <div class="quote">"${D.first_prompt[1].replace(/</g,"&lt;")}"</div>
   <h2>Longest run · ${fmt(D.longest[0])} steps</h2>
   <div class="quote">"${D.longest[1].replace(/</g,"&lt;")}"</div>
   <p class="sub">Catchphrases: ${D.phrases.map(([p,c]) => `"${p}" (${c}×)`).join(" · ")}</p>`,
  `<div class="tag">2026 Archetype</div>
   <h1>${persona}</h1>
   <div class="grid">
     <div class="card"><b>${fmt(D.total_convos)}</b><small>Conversations</small></div>
     <div class="card"><b>${fmt(D.prompts)}</b><small>Prompts</small></div>
     <div class="card"><b>${fmt(D.tool_calls)}</b><small>Tool calls</small></div>
     <div class="card"><b>$${D.api_cost}</b><small>Est. API value</small></div>
   </div>
   <p class="sub">Top tool: <b>${D.top_tools[0]?.[0] || "N/A"}</b> · Top ext: <b>${D.top_exts[0]?.[0] || "N/A"}</b> · ${D.streak}d streak</p>
   <div class="btns"><button class="btn" id="copy">Copy summary</button><button class="btn" id="png">Save PNG</button><button class="btn" id="prt">Print</button><div class="sw" id="sw"></div></div>`
];
const deck = document.getElementById("deck"), bars = document.getElementById("bars"), pauseBtn = document.getElementById("pause"), muteBtn = document.getElementById("mute");
let ac, muted = false;
const chime = i => {
  if (muted) return;
  ac = ac || new (window.AudioContext || window.webkitAudioContext)();
  if (ac.state === "suspended") ac.resume().catch(() => {});
  const f = [261.6,293.7,329.6,349.2,392,440,493.9,523.3,587.3,659.3][i % 10];
  [f, f * 1.5].forEach((freq, k) => {
    const o = ac.createOscillator(), g = ac.createGain();
    o.type = k ? "triangle" : "sine"; o.frequency.value = freq;
    g.gain.setValueAtTime(0.05, ac.currentTime);
    g.gain.exponentialRampToValueAtTime(0.001, ac.currentTime + .45);
    o.connect(g); g.connect(ac.destination); o.start(); o.stop(ac.currentTime + .45);
  });
};
slides.forEach((h, i) => {
  const b = document.createElement("div"); b.className = "bar"; b.innerHTML = "<i></i>"; bars.appendChild(b);
  const s = document.createElement("div"); s.className = `slide g${i}`; s.innerHTML = h; deck.appendChild(s);
});
let idx = 0, paused = false, timer;
const resetTimer = () => {
  clearTimeout(timer);
  if (!paused && idx < slides.length - 1) timer = setTimeout(() => show(idx + 1), 6000);
};
const countUp = el => {
  const target = +el.dataset.n, suf = el.dataset.suf || "", t0 = performance.now();
  const step = now => {
    const p = Math.min(1, (now - t0) / 550);
    el.textContent = fmt(Math.round(target * (1 - (1 - p) ** 3))) + suf;
    if (p < 1) requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
};
const burst = () => {
  const cv = document.getElementById("fx"), ctx = cv.getContext("2d");
  cv.width = deck.clientWidth; cv.height = deck.clientHeight;
  const pts = Array.from({length: 55}, () => ({
    x: cv.width / 2, y: cv.height * .45,
    vx: (Math.random() - .5) * 9, vy: (Math.random() - .8) * 9,
    c: ["#1DB954","#8b5cf6","#ec4899","#f59e0b","#fff"][Math.floor(Math.random() * 5)],
    a: 1
  }));
  const draw = () => {
    ctx.clearRect(0, 0, cv.width, cv.height);
    pts.forEach(p => {
      p.x += p.vx; p.y += p.vy; p.vy += .22; p.a -= .015;
      ctx.globalAlpha = Math.max(0, p.a); ctx.fillStyle = p.c;
      ctx.fillRect(p.x, p.y, 6, 6);
    });
    if (pts.some(p => p.a > 0)) requestAnimationFrame(draw);
  };
  draw();
};
const show = n => {
  idx = (n + slides.length) % slides.length;
  document.querySelectorAll(".slide").forEach((s, i) => {
    s.classList.toggle("on", i === idx);
    if (i === idx) s.querySelectorAll("[data-n]").forEach(countUp);
  });
  document.querySelectorAll(".bar").forEach((b, i) => {
    b.classList.remove("done", "on");
    void b.offsetWidth;
    if (i < idx) b.classList.add("done");
    if (i === idx) b.classList.add("on");
  });
  if (idx === slides.length - 1) burst();
  chime(idx);
  resetTimer();
};
const togglePause = () => {
  paused = !paused;
  deck.classList.toggle("paused", paused);
  pauseBtn.textContent = paused ? "▶" : "❚❚";
  resetTimer();
};
document.querySelectorAll(".qbtn").forEach(b => b.onclick = e => {
  e.stopPropagation();
  const v = +b.dataset.v;
  b.classList.add(v === D.est_hours ? "ok" : "no");
  document.getElementById("qres").innerHTML = `Exact active time: <b>${D.est_hours} hours</b> across ${D.active_days} logged days.`;
});
muteBtn.onclick = e => { e.stopPropagation(); muted = !muted; muteBtn.textContent = muted ? "🔇" : "🔊"; if (!muted) chime(idx); };
pauseBtn.onclick = e => { e.stopPropagation(); togglePause(); };
let hold = false;
document.querySelector(".nav").onpointerdown = () => { if (!paused) { hold = true; togglePause(); } };
onpointerup = () => { if (hold) { hold = false; togglePause(); } };
document.getElementById("prev").onclick = () => show(idx - 1);
document.getElementById("next").onclick = () => show(idx + 1);
document.getElementById("copy").onclick = e => {
  e.stopPropagation();
  navigator.clipboard.writeText(`Antigravity Wrapped ${D.year}: ${persona} | ${D.total_convos} convos | ${D.prompts} prompts | ${D.tool_calls} tool calls | ${D.tokens_k}K tokens (~$${D.api_cost}) | ${D.streak}d streak`);
  e.target.textContent = "Copied!";
  setTimeout(() => e.target.textContent = "Copy summary", 1500);
};
document.getElementById("prt").onclick = e => { e.stopPropagation(); window.print(); };
let themeIdx = 0;
const cols = [["#1DB954","#8b5cf6"],["#8b5cf6","#ec4899"],["#f59e0b","#ef4444"],["#06b6d4","#3b82f6"]];
cols.forEach(([c1,c2], k) => {
  const dot = document.createElement("i");
  dot.style.background = c1;
  dot.onclick = e => { e.stopPropagation(); themeIdx = k; document.querySelector(".slide.g10").style.background = `linear-gradient(155deg,${c1} 0%,#121212 50%,${c2} 100%)`; };
  document.getElementById("sw").appendChild(dot);
});
document.getElementById("png").onclick = e => {
  e.stopPropagation();
  const cv = document.createElement("canvas"); cv.width = 1080; cv.height = 1920;
  const x = cv.getContext("2d"), [c1, c2] = cols[themeIdx];
  const g = x.createLinearGradient(0, 0, 1080, 1920);
  g.addColorStop(0, c1); g.addColorStop(.5, "#121212"); g.addColorStop(1, c2);
  x.fillStyle = g; x.fillRect(0, 0, 1080, 1920);
  x.fillStyle = "rgba(255,255,255,.75)"; x.font = "700 32px system-ui"; x.fillText(`${D.year} ARCHETYPE`, 90, 340);
  x.fillStyle = "#fff"; x.font = "900 104px system-ui";
  persona.split(" ").forEach((w, i) => x.fillText(w, 90, 460 + i * 114));
  const cards = [[fmt(D.total_convos),"Conversations"],[fmt(D.prompts),"Prompts"],[fmt(D.tool_calls),"Tool calls"],["$" + D.api_cost,"Est. API value"]];
  cards.forEach(([v, lbl], i) => {
    const cx = 90 + (i % 2) * 465, cy = 760 + Math.floor(i / 2) * 250;
    x.fillStyle = "rgba(0,0,0,.35)"; x.beginPath(); x.roundRect(cx, cy, 435, 220, 32); x.fill();
    x.strokeStyle = "rgba(255,255,255,.2)"; x.lineWidth = 3; x.stroke();
    x.fillStyle = "#fff"; x.font = "900 68px system-ui"; x.fillText(v, cx + 36, cy + 115);
    x.fillStyle = "rgba(255,255,255,.75)"; x.font = "600 30px system-ui"; x.fillText(lbl, cx + 36, cy + 170);
  });
  x.fillStyle = "rgba(255,255,255,.9)"; x.font = "600 36px system-ui";
  x.fillText(`Top tool: ${D.top_tools[0]?.[0] || "N/A"}  ·  Top ext: ${D.top_exts[0]?.[0] || "N/A"}  ·  ${D.streak}d streak`, 90, 1340);
  x.fillStyle = "rgba(255,255,255,.5)"; x.font = "700 28px system-ui"; x.fillText("ANTIGRAVITY WRAPPED", 90, 1800);
  const a = document.createElement("a"); a.download = `antigravity-wrapped-${D.year}.png`; a.href = cv.toDataURL("image/png"); a.click();
};
onkeydown = e => {
  if (e.key === "ArrowRight") show(idx + 1);
  if (e.key === "ArrowLeft") show(idx - 1);
  if (e.key === " " || e.key.toLowerCase() === "p") { e.preventDefault(); togglePause(); }
  if (e.key.toLowerCase() === "m") muteBtn.click();
};
show(0);
</script>
</body>
</html>
"""

def render(data):
    return HTML.replace("{{YEAR}}", str(data["year"])).replace("{{DATA}}", json.dumps(data))
