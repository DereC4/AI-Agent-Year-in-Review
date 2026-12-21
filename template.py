import json

HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>AI Agent Year in Review {{YEAR}}</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{background:#09090b;color:#fff;font-family:system-ui,-apple-system,sans-serif;height:100vh;display:grid;place-items:center;overflow:hidden;user-select:none}
.deck{position:relative;width:min(480px,96vw);height:min(860px,94vh);border-radius:24px;overflow:hidden;box-shadow:0 24px 80px #000a;background:#111}
.bars{position:absolute;top:14px;left:14px;right:142px;display:flex;gap:4px;z-index:20}
.bar{flex:1;height:3px;background:#fff3;border-radius:2px;overflow:hidden}
.bar i{display:block;height:100%;width:0;background:#fff}
.bar.done i{width:100%}
.bar.on i{animation:prog 6s linear forwards}
.deck.paused .bar.on i{animation-play-state:paused}
@keyframes prog{from{width:0}to{width:100%}}
.ctrl{position:absolute;top:8px;right:12px;z-index:20;display:flex;gap:6px}
.ctrl button{background:#0005;border:1px solid #fff3;color:#fff;width:26px;height:26px;border-radius:50%;font-size:10px;cursor:pointer;display:grid;place-items:center}
.slide{position:absolute;inset:0;padding:56px 32px 38px;display:none;flex-direction:column;justify-content:center;gap:15px;animation:in .35s ease}
.slide.on{display:flex}
@keyframes in{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.tag{font-size:11px;letter-spacing:.15em;text-transform:uppercase;opacity:.78;font-weight:700}
h1{font-size:38px;line-height:1.05;font-weight:900;letter-spacing:-.03em}
h2{font-size:27px;line-height:1.12;font-weight:800;letter-spacing:-.02em}
.big{font-size:62px;font-weight:900;line-height:1;letter-spacing:-.04em}
.sub{font-size:14px;line-height:1.45;opacity:.88}
.list{display:flex;flex-direction:column;gap:8px;margin-top:4px}
.row{display:flex;align-items:center;gap:10px;font-size:13px;font-weight:600}
.row span:first-child{width:120px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.track{flex:1;height:9px;background:#fff2;border-radius:99px;overflow:hidden}
.fill{height:100%;background:#fff;border-radius:99px;transform-origin:left}
.slide.on .fill{animation:grow .6s cubic-bezier(.2,.8,.2,1) both}
@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.hrs{display:flex;align-items:flex-end;gap:3px;height:74px;padding-top:6px}
.hrs div,.wk div{flex:1;background:#fff4;border-radius:3px 3px 0 0;min-height:4px}
.hrs div.pk,.wk div.pk{background:#1DB954}
.wk{display:flex;align-items:flex-end;gap:6px;height:38px}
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
.pack{position:relative;height:150px;z-index:20;cursor:pointer}
.pcard{position:absolute;inset:0;background:linear-gradient(145deg,#1c1c24,#111116);border:1px solid #fff3;border-radius:16px;padding:18px;display:flex;flex-direction:column;justify-content:space-between;box-shadow:0 8px 24px #0008;transition:transform .28s,opacity .28s}
.pcard.away{transform:translateX(115%) rotate(10deg)!important;opacity:0}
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
.nav{position:absolute;inset:0;display:flex;z-index:1}
.nav div{flex:1;cursor:pointer}
.hint{position:absolute;bottom:10px;left:0;right:0;text-align:center;font-size:11px;opacity:.55;z-index:12;pointer-events:none}
canvas#fx{position:absolute;inset:0;pointer-events:none;z-index:15}
canvas#gl{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:3;opacity:.28;mix-blend-mode:screen}
.slide{z-index:2;pointer-events:none}
.pack,.quiz,.qbtn,.btn,.sw,.sw i{pointer-events:auto}
.g0{background:radial-gradient(circle at 20% 20%,#1DB954,#0d3b26 60%,#09090b)}
.g1{background:radial-gradient(circle at 80% 15%,#0ea5e9,#0c4a6e 65%,#09090b)}
.g2{background:radial-gradient(circle at 25% 75%,#a855f7,#3b0764 65%,#09090b)}
.g3{background:radial-gradient(circle at 80% 15%,#6366f1,#1e1b4b 65%,#09090b)}
.g4{background:radial-gradient(circle at 20% 80%,#8b5cf6,#3b0764 65%,#09090b)}
.g5{background:radial-gradient(circle at 80% 25%,#ec4899,#500724 65%,#09090b)}
.g6{background:radial-gradient(circle at 80% 75%,#f59e0b,#451a03 65%,#09090b)}
.g7{background:radial-gradient(circle at 30% 30%,#06b6d4,#083344 65%,#09090b)}
.g8{background:radial-gradient(circle at 70% 20%,#f43f5e,#4c0519 65%,#09090b)}
.g9{background:radial-gradient(circle at 40% 20%,#10b981,#064e3b 65%,#09090b)}
.g10{background:radial-gradient(circle at 60% 75%,#eab308,#422006 65%,#09090b)}
.g11{background:linear-gradient(155deg,#1DB954 0%,#121212 48%,#8b5cf6 100%)}
.deck.dash{width:min(1100px,96vw);height:92vh;overflow-y:auto;padding:54px 20px 24px;display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));grid-auto-rows:max-content;gap:14px}
.deck.dash .bars,.deck.dash .nav,.deck.dash .hint,.deck.dash canvas#fx,.deck.dash canvas#gl{display:none}
.deck.dash .slide{position:relative;inset:auto;display:flex;justify-content:flex-start;height:100%;min-height:0;border-radius:18px;padding:20px;gap:10px;animation:none}
.deck.dash .big{font-size:46px}
.deck.dash h1{font-size:30px}
.deck.dash h2{font-size:21px}
.deck.dash .hrs{height:52px}
.deck.dash .btn{padding:7px 11px;font-size:11px}
@media print{body{background:#fff}.deck{box-shadow:none;width:480px;height:860px;-webkit-print-color-adjust:exact;print-color-adjust:exact}.bars,.ctrl,.hint,.btns{display:none}}
</style>
</head>
<body>
<div class="deck" id="deck">
  <canvas id="gl"></canvas>
  <div class="bars" id="bars"></div>
  <div class="ctrl"><button id="thm" title="Theme (T)">🎨</button><button id="dash" title="Dashboard (D)">⊞</button><button id="mute" title="Sound (M)">🔊</button><button id="pause" title="Pause (Space/P)">❚❚</button></div>
  <canvas id="fx"></canvas>
  <div class="nav"><div id="prev"></div><div id="next"></div></div>
  <div class="hint">Tap left / right · Space/P pause · M mute</div>
</div>
<script>
const Q = new URLSearchParams(location.search);
const D = Q.get("demo") === "1" ? {year:2026,user:"Alex",total_convos:312,bg_sessions:40,by_ai:[["Antigravity",210,940],["Claude Code",68,310],["Codex",34,120]],crossovers:19,artifacts:24,months:[["Sep",42],["Oct",78],["Nov",112],["Dec",80]],first_date:"Sep 01",last_date:"Dec 21",first_prompt:["Sep 01","Build a minimal local dashboard"],prompts:1370,responses:3920,tool_calls:4210,errors:38,subagents:14,media_cnt:44,swear_cnt:9,no_cnt:52,slang_cnt:31,daily_toks:[["2026-12-01",120000],["2026-12-02",290000],["2026-12-03",410000]],delegations:[["manage_task",180],["invoke_subagent",14]],top_tools:[["run_command",1400],["read_file",620],["edit_file",490],["search_web",310]],top_exts:[[".py",310],[".ts",240],[".json",120]],top_cmds:[["python",210],["git",145],["npm",98]],top_projs:[["agent-kit",320],["cli-tools",180],["docs-site",95]],top_skills:[["/plan",18],["/boost",9]],top_models:[["Gemini 4 Hydrogen (Medium)",1800],["Claude Sonnet 5.5 (Low)",620]],domains:[["Systems & CLI",410],["Web & UI",290],["Minecraft",110]],in_kb:420,out_kb:890,think_kb:410,tokens_k:64200,cache_m:210.4,cache_pct:82,lines_written:4820,mcp_calls:26,api_cost:94.5,est_hours:41.2,hours:[80,60,40,10,5,2,10,30,90,180,240,260,210,190,280,310,390,290,180,140,160,220,170,110],weekdays:[610,720,540,490,630,380,450],peak_hour:16,night_pct:14,active_days:48,streak:19,daily:[["2026-12-01",140],["2026-12-02",280],["2026-12-03",390]],turns_per_prompt:2.9,err_pct:0.9,top_day:["2026-12-03",390],longest:[640,"Refactor the pipeline cleanly"],top_words:[["python",140],["build",110],["test",95]],phrases:[["done",84],["fixed",31]]} : {{DATA}};
const L = {{LABELS}};
const fmt = n => Number(n).toLocaleString();
const hr = h => (h % 12 || 12) + (h < 12 ? " AM" : " PM");
const maxTool = Math.max(1, D.top_tools[0]?.[1] || 1);
const maxExt = Math.max(1, D.top_exts[0]?.[1] || 1);
const maxMo = Math.max(1, ...D.months.map(([,v]) => v));
const maxAi = Math.max(1, D.by_ai[0]?.[1] || 1);
const maxDom = Math.max(1, D.domains[0]?.[1] || 1);
const maxHr = Math.max(1, ...D.hours);
const maxWk = Math.max(1, ...D.weekdays);
const maxDay = Math.max(1, ...D.daily.map(([,v]) => v));
const maxTok = Math.max(1, ...(D.daily_toks || []).map(([,v]) => v));
const pkWk = D.weekdays.indexOf(maxWk);
const wDays = ["M","T","W","T","F","S","S"];
const PERSONAS = ["Midnight Builder","Daylight Architect","Terminal Commander","Polyglot Tinkerer","Streak Machine","Prompt Minimalist","Marathon Runner","Subagent Maestro","Night-Owl Modsmith","Dawn Sprinter","Weekend Shipper","Deep Thinker","Refactor Monk","Bug Hunter","Script Alchemist","Cloud Wrangler","Rapid Prototyper","Silent Shipper","Tool Virtuoso","Chaos Tamer","Stack Whisperer","Flow State Legend","Systems Crafter","Zero-G Pilot","Prompt Poet","Cache Wizard","Pipeline Boss","Code Astronaut"];
const pIdx = (D.peak_hour * 3 + D.streak + D.top_exts.length * 5 + (D.night_pct >= 20 ? 8 : 0) + (D.subagents > 3 ? 7 : 0)) % PERSONAS.length;
const persona = PERSONAS[pIdx];
const rel = D.turns_per_prompt >= 3 ? "Sparring Partners" : D.subagents >= 5 ? "Command & Crew" : D.streak >= 14 ? "Daily Co-Pilots" : "Weekend Jam";
const avgH = Math.round(D.hours.reduce((a, v, i) => a + v * i, 0) / Math.max(1, D.hours.reduce((a, b) => a + b, 0)));
const CITIES = ["Honolulu","Anchorage","San Francisco","Denver","Chicago","New York","São Paulo","Reykjavik","London","Berlin","Cairo","Dubai","Mumbai","Bangkok","Singapore","Tokyo","Sydney","Auckland"];
const twinCity = CITIES[((avgH - 14 + 24) % 24) % CITIES.length];
const qOpts = [Math.max(1, Math.round(D.est_hours * .5)), D.est_hours, Math.round(D.est_hours * 1.7)];
const rawSlides = [
  `<div class="tag">${L.title} · ${D.year}</div>
   <h1>${D.user ? D.user + ", your" : "Your"} year in the agent seat.</h1>
   <div class="big" data-n="${D.total_convos}">0</div>
   <p class="sub">${D.first_date} – ${D.last_date} · <b>${D.streak}-day</b> streak · ${D.bg_sessions} background runs separated.</p>`,
  `<div class="tag">Your AI lineup</div>
   <h2>Top AI: ${D.by_ai[0]?.[0] || "Antigravity"}</h2>
   <div class="list">${D.by_ai.map(([ai,c,p]) => `<div class="row"><span>${ai}</span><div class="track"><div class="fill" style="width:${Math.round(100*c/maxAi)}%"></div></div><span>${fmt(c)} · ${fmt(p)}p</span></div>`).join("")}</div>
   <p class="sub">${D.by_ai.length > 1 ? `<b>${D.crossovers}</b> crossover days using multiple AIs.` : "Solo driver · pass --zip or install Claude/Codex/Gemini CLI/Cursor."}</p>`,
  D.months.length ? `<div class="tag">Month by month</div>
   <h2>Peak month: ${D.months.reduce((a,b)=>b[1]>a[1]?b:a,["N/A",0])[0]}</h2>
   <div class="list">${D.months.map(([m,v]) => `<div class="row"><span>${m} ${D.year}</span><div class="track"><div class="fill" style="width:${Math.round(100*v/maxMo)}%"></div></div><span>${fmt(v)}</span></div>`).join("")}</div>` : "",
  `<div class="tag">Quick quiz</div>
   <h2>How many active hours did you log?</h2>
   <div class="quiz" id="quiz">${qOpts.map(v => `<button class="qbtn" data-v="${v}">${v} hours</button>`).join("")}</div>
   <p class="sub" id="qres">Tap a guess before revealing.</p>`,
  `<div class="tag">Agent brainpower & cost</div>
   <div class="big" data-n="${D.tokens_k}" data-suf="K">0</div>
   <h2>tokens · ~$${D.api_cost} API value</h2>
   <div class="hrs">${(D.daily_toks || []).map(([d,v]) => `<div class="pk" style="height:${Math.max(6,Math.round(100*v/maxTok))}%" title="${d}: ${fmt(v)} tok"></div>`).join("")}</div>
   <div class="grid">
     <div class="card"><b>${D.cache_pct || 0}%</b><small>Cache hit (${D.cache_m || 0}M)</small></div>
     <div class="card"><b>${fmt(D.lines_written || 0)}</b><small>Lines written</small></div>
     <div class="card"><b>${D.think_kb} KB</b><small>Hidden reasoning</small></div>
     <div class="card"><b>${D.mcp_calls || 0}</b><small>MCP calls</small></div>
   </div>
   <div class="chips">${D.top_models.map(([m,v]) => `<span class="chip">${m} · ${v}</span>`).join("")}</div>`,
  D.top_projs.length ? `<div class="tag">Top projects pack</div>
   <h2>Tap card to cycle top 5</h2>
   <div class="pack" id="pack">${D.top_projs.map(([p,v], i) => `<div class="pcard" style="transform:translateY(${i*4}px) scale(${1-i*.03});z-index:${10-i}"><div class="tag">#${i+1} Workspace</div><h2>${p}</h2><small>${fmt(v)} file touches</small></div>`).join("")}</div>
   <div class="list">${D.domains.slice(0,3).map(([d,v]) => `<div class="row"><span>${d}</span><div class="track"><div class="fill" style="width:${Math.round(100*v/maxDom)}%"></div></div><span>${fmt(v)}</span></div>`).join("")}</div>` : "",
  `<div class="tag">Toolkit & skills</div>
   <h2>${fmt(D.tool_calls)} tool calls</h2>
   <div class="list">${D.top_tools.map(([k,v]) => `<div class="row"><span>${k}</span><div class="track"><div class="fill" style="width:${Math.round(100*v/maxTool)}%"></div></div><span>${fmt(v)}</span></div>`).join("")}</div>
   ${D.top_skills.length ? `<div class="chips">${D.top_skills.map(([s,v]) => `<span class="chip">${s} · ${v}</span>`).join("")}</div>` : ""}`,
  `<div class="tag">Language & terminal DNA</div>
   <h2>What you built & ran</h2>
   <div class="list">${D.top_exts.map(([k,v]) => `<div class="row"><span>${k}</span><div class="track"><div class="fill" style="width:${Math.round(100*v/maxExt)}%"></div></div><span>${fmt(v)}</span></div>`).join("")}</div>
   <div class="chips">${D.top_cmds.map(([c,v]) => `<span class="chip">${c} · ${v}</span>`).join("")}</div>`,
  `<div class="tag">Clock & twin city</div>
   <h2>Peak: ${hr(D.peak_hour)} · ${twinCity}</h2>
   <div class="hrs">${D.hours.map((v,i) => `<div class="${i===D.peak_hour?"pk":""}" style="height:${Math.max(5,Math.round(100*v/maxHr))}%" title="${hr(i)}: ${v}"></div>`).join("")}</div>
   <div class="wk">${D.weekdays.map((v,i) => `<div class="${i===pkWk?"pk":""}" style="height:${Math.max(8,Math.round(100*v/maxWk))}%"></div>`).join("")}</div>
   <div class="wk-lbl">${wDays.map(d => `<span>${d}</span>`).join("")}</div>
   <div class="hm">${D.daily.map(([d,v]) => `<i style="opacity:${(0.2 + 0.8 * v / maxDay).toFixed(2)}" title="${d}: ${v} steps"></i>`).join("")}</div>
   <p class="sub"><b>${D.night_pct}%</b> 12–5 AM · <b>${D.turns_per_prompt}×</b> turns/prompt · <b>${D.err_pct}%</b> error rate</p>`,
  (D.media_cnt || D.swear_cnt || D.no_cnt) ? `<div class="tag">Unlocked chapters</div>
   <h2>The unspoken moments</h2>
   <div class="grid">
     <div class="card"><b>${D.media_cnt}</b><small>Media sent</small></div>
     <div class="card"><b>${D.no_cnt || 0}</b><small>"No / stop / wrong"</small></div>
     <div class="card"><b>${D.slang_cnt || 0}</b><small>Slang & retries</small></div>
     <div class="card"><b>${D.swear_cnt}</b><small>Frustration spikes</small></div>
   </div>
   <p class="sub">Relationship: <b>${rel}</b> · ${D.subagents} subagents · ${D.artifacts} artifacts</p>` : "",
  `<div class="tag">The receipts</div>
   <h2>Earliest transcript · ${D.first_prompt[0]}</h2>
   <div class="quote">"${D.first_prompt[1].replace(/</g,"&lt;")}"</div>
   <h2>Longest run · ${fmt(D.longest[0])} steps</h2>
   <div class="quote">"${D.longest[1].replace(/</g,"&lt;")}"</div>
   <p class="sub">History starts <b>${D.first_date}</b> (full transcripts from ${D.first_prompt[0]}) · Catchphrases: ${D.phrases.map(([p,c]) => `"${p}" (${c}×)`).join(" · ")}</p>`,
  `<div class="tag">${D.year} Archetype · ${rel}</div>
   <h1>${persona}</h1>
   <div class="grid">
     <div class="card"><b>${fmt(D.total_convos)}</b><small>Conversations</small></div>
     <div class="card"><b>${fmt(D.prompts)}</b><small>Prompts</small></div>
     <div class="card"><b>${fmt(D.tool_calls)}</b><small>Tool calls</small></div>
     <div class="card"><b>$${D.api_cost}</b><small>Est. API value</small></div>
   </div>
   <p class="sub">Top tool: <b>${D.top_tools[0]?.[0] || "N/A"}</b> · Top ext: <b>${D.top_exts[0]?.[0] || "N/A"}</b> · ${D.streak}d streak</p>
   <div class="btns"><button class="btn" id="copy">Copy</button><button class="btn" id="png">Story PNG</button><button class="btn" id="sq">Square PNG</button><button class="btn" id="prt">Print</button><div class="sw" id="sw"></div></div>`
];
const slides = rawSlides.filter(Boolean);
const deck = document.getElementById("deck"), bars = document.getElementById("bars"), pauseBtn = document.getElementById("pause"), muteBtn = document.getElementById("mute");
let ac, muted = Q.get("mute") === "1";
if (muted) muteBtn.textContent = "🔇";
const chime = i => {
  if (muted) return;
  ac = ac || new (window.AudioContext || window.webkitAudioContext)();
  if (ac.state === "suspended") ac.resume().catch(() => {});
  const f = [261.6,293.7,329.6,349.2,392,440,493.9,523.3,587.3,659.3,698.5,784][i % 12];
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
  const s = document.createElement("div"); s.className = `slide g${i % 12}`; s.innerHTML = h; deck.appendChild(s);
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
const pack = document.getElementById("pack");
if (pack) {
  let pi = 0;
  pack.onclick = e => {
    e.stopPropagation();
    const cs = [...pack.querySelectorAll(".pcard")], front = cs[pi];
    front.classList.add("away");
    pi = (pi + 1) % cs.length;
    setTimeout(() => {
      front.classList.remove("away");
      cs.forEach((c, i) => {
        const o = (i - pi + cs.length) % cs.length;
        c.style.transform = `translateY(${o*4}px) scale(${1-o*.03})`;
        c.style.zIndex = cs.length - o;
      });
    }, 220);
  };
}
document.querySelectorAll(".qbtn").forEach(b => b.onclick = e => {
  e.stopPropagation();
  const v = +b.dataset.v;
  b.classList.add(v === D.est_hours ? "ok" : "no");
  document.getElementById("qres").innerHTML = `Exact active time: <b>${D.est_hours} hours</b> across ${D.active_days} logged days.`;
});
muteBtn.onclick = e => { e.stopPropagation(); muted = !muted; muteBtn.textContent = muted ? "🔇" : "🔊"; if (!muted) chime(idx); };
pauseBtn.onclick = e => { e.stopPropagation(); togglePause(); };
let hold = false, tx = 0;
const navEl = document.querySelector(".nav");
navEl.onpointerdown = () => { if (!paused) { hold = true; togglePause(); } };
onpointerup = () => { if (hold) { hold = false; togglePause(); } };
navEl.ontouchstart = e => { tx = e.touches[0].clientX; };
navEl.ontouchend = e => { const dx = e.changedTouches[0].clientX - tx; if (Math.abs(dx) > 40) show(idx + (dx < 0 ? 1 : -1)); };
document.getElementById("prev").onclick = () => show(idx - 1);
document.getElementById("next").onclick = () => show(idx + 1);
document.getElementById("copy").onclick = e => {
  e.stopPropagation();
  navigator.clipboard.writeText(`AI Agent Year in Review ${D.year}: ${persona} (${rel}) | ${D.total_convos} convos | ${D.prompts} prompts | ${D.tool_calls} tool calls | ${D.tokens_k}K tokens (~$${D.api_cost}) | ${D.streak}d streak`);
  e.target.textContent = "Copied!";
  setTimeout(() => e.target.textContent = "Copy", 1500);
};
document.getElementById("prt").onclick = e => { e.stopPropagation(); window.print(); };
let themeIdx = 0;
const cols = [["#1DB954","#8b5cf6"],["#8b5cf6","#ec4899"],["#f59e0b","#ef4444"],["#06b6d4","#3b82f6"]];
const applyTheme = k => {
  themeIdx = k % cols.length;
  const [c1, c2] = cols[themeIdx];
  document.querySelectorAll(".slide").forEach((s, i) => {
    s.style.background = `radial-gradient(circle at ${(i*37)%80+10}% ${(i*53)%70+15}%,${i%2?c2:c1},#121212 70%,#09090b)`;
  });
};
cols.forEach(([c1], k) => {
  const dot = document.createElement("i");
  dot.style.background = c1;
  dot.onclick = e => { e.stopPropagation(); applyTheme(k); };
  document.getElementById("sw").appendChild(dot);
});
document.getElementById("thm").onclick = e => { e.stopPropagation(); applyTheme(themeIdx + 1); };
const toggleDash = () => {
  deck.classList.toggle("dash");
  if (deck.classList.contains("dash")) document.querySelectorAll("[data-n]").forEach(countUp);
};
document.getElementById("dash").onclick = e => { e.stopPropagation(); toggleDash(); };
const exportPng = (w, h) => {
  const cv = document.createElement("canvas"); cv.width = w; cv.height = h;
  const x = cv.getContext("2d"), [c1, c2] = cols[themeIdx], s = h === 1080 ? .68 : 1;
  const g = x.createLinearGradient(0, 0, w, h);
  g.addColorStop(0, c1); g.addColorStop(.5, "#121212"); g.addColorStop(1, c2);
  x.fillStyle = g; x.fillRect(0, 0, w, h);
  x.fillStyle = "rgba(255,255,255,.75)"; x.font = `700 ${Math.round(32*s)}px system-ui`; x.fillText(`${D.year} ARCHETYPE · ${rel.toUpperCase()}`, 80, Math.round(280*s));
  x.fillStyle = "#fff"; x.font = `900 ${Math.round(98*s)}px system-ui`;
  persona.split(" ").forEach((wd, i) => x.fillText(wd, 80, Math.round((390 + i * 106)*s)));
  const cards = [[fmt(D.total_convos),"Conversations"],[fmt(D.prompts),"Prompts"],[fmt(D.tool_calls),"Tool calls"],["$" + D.api_cost,"Est. API value"]];
  cards.forEach(([v, lbl], i) => {
    const cx = 80 + (i % 2) * (w === 1080 ? 465 : 465), cy = Math.round((680 + Math.floor(i / 2) * 240)*s);
    x.fillStyle = "rgba(0,0,0,.35)"; x.beginPath(); x.roundRect(cx, cy, 435, Math.round(210*s), 28); x.fill();
    x.strokeStyle = "rgba(255,255,255,.2)"; x.lineWidth = 3; x.stroke();
    x.fillStyle = "#fff"; x.font = `900 ${Math.round(64*s)}px system-ui`; x.fillText(v, cx + 32, cy + Math.round(108*s));
    x.fillStyle = "rgba(255,255,255,.75)"; x.font = `600 ${Math.round(28*s)}px system-ui`; x.fillText(lbl, cx + 32, cy + Math.round(160*s));
  });
  x.fillStyle = "rgba(255,255,255,.9)"; x.font = `600 ${Math.round(32*s)}px system-ui`;
  x.fillText(`Top tool: ${D.top_tools[0]?.[0] || "N/A"}  ·  Top ext: ${D.top_exts[0]?.[0] || "N/A"}  ·  ${D.streak}d streak`, 80, Math.round(1260*s));
  x.fillStyle = "rgba(255,255,255,.5)"; x.font = `700 ${Math.round(26*s)}px system-ui`; x.fillText("AI AGENT YEAR IN REVIEW", 80, h - 80);
  const a = document.createElement("a"); a.download = `ai-agent-year-in-review-${D.year}-${w}x${h}.png`; a.href = cv.toDataURL("image/png"); a.click();
};
document.getElementById("png").onclick = e => { e.stopPropagation(); exportPng(1080, 1920); };
document.getElementById("sq").onclick = e => { e.stopPropagation(); exportPng(1080, 1080); };
onkeydown = e => {
  if (e.key === "ArrowRight") show(idx + 1);
  if (e.key === "ArrowLeft") show(idx - 1);
  if (e.key === " " || e.key.toLowerCase() === "p") { e.preventDefault(); togglePause(); }
  if (e.key.toLowerCase() === "m") muteBtn.click();
  if (e.key.toLowerCase() === "t") applyTheme(themeIdx + 1);
  if (e.key.toLowerCase() === "d") toggleDash();
};
show(0);
(() => {
  const c = document.getElementById("gl"), gl = c.getContext("webgl");
  if (!gl) return;
  const sh = (t, s) => { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); return o; };
  const pr = gl.createProgram();
  gl.attachShader(pr, sh(gl.VERTEX_SHADER, "attribute vec2 p;void main(){gl_Position=vec4(p,0,1);}"));
  gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, "precision mediump float;uniform float t;uniform vec2 r;void main(){vec2 u=gl_FragCoord.xy/r;float v=sin(u.x*3.+t)+cos(u.y*3.-t*.7)+sin((u.x+u.y)*2.+t*.5);gl_FragColor=vec4(.1+.3*sin(v),.4+.3*cos(v),.5+.4*sin(v+1.),1.);}"));
  gl.linkProgram(pr); gl.useProgram(pr);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1,-1,1,-1,-1,1,1,1]), gl.STATIC_DRAW);
  const loc = gl.getAttribLocation(pr, "p"); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
  const loop = ms => {
    c.width = deck.clientWidth; c.height = deck.clientHeight; gl.viewport(0, 0, c.width, c.height);
    gl.uniform1f(gl.getUniformLocation(pr, "t"), ms * .001);
    gl.uniform2f(gl.getUniformLocation(pr, "r"), c.width, c.height);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    requestAnimationFrame(loop);
  };
  requestAnimationFrame(loop);
})();
</script>
</body>
</html>
"""

I18N = {
    "en": {"title": "AI Agent Year in Review", "intro": "Your year in the agent seat."},
    "es": {"title": "AI Agent Year in Review", "intro": "Tu año con el agente."},
    "zh": {"title": "AI Agent 年度总结", "intro": "你的 AI 编程年度回顾。"},
}

def render(data, lang="en"):
    lbl = I18N.get(lang, I18N["en"])
    return HTML.replace("{{YEAR}}", str(data["year"])).replace("{{DATA}}", json.dumps(data)).replace("{{LABELS}}", json.dumps(lbl))
