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
.deck{position:relative;width:min(420px,100vw);height:min(760px,100vh);border-radius:24px;overflow:hidden;box-shadow:0 24px 80px #000a;background:#111}
.bars{position:absolute;top:14px;left:14px;right:14px;display:flex;gap:5px;z-index:10}
.bar{flex:1;height:3px;background:#fff3;border-radius:2px;overflow:hidden}
.bar i{display:block;height:100%;width:0;background:#fff;transition:width .25s}
.bar.done i{width:100%}
.bar.on i{width:100%}
.slide{position:absolute;inset:0;padding:48px 28px 32px;display:none;flex-direction:column;justify-content:center;gap:18px;animation:in .35s ease}
.slide.on{display:flex}
@keyframes in{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.tag{font-size:12px;letter-spacing:.14em;text-transform:uppercase;opacity:.78;font-weight:700}
h1{font-size:44px;line-height:1.04;font-weight:900;letter-spacing:-.03em}
h2{font-size:32px;line-height:1.1;font-weight:800;letter-spacing:-.02em}
.big{font-size:68px;font-weight:900;line-height:1;letter-spacing:-.04em}
.sub{font-size:16px;line-height:1.45;opacity:.88}
.list{display:flex;flex-direction:column;gap:10px;margin-top:6px}
.row{display:flex;align-items:center;gap:10px;font-size:14px;font-weight:600}
.row span:first-child{width:128px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.track{flex:1;height:10px;background:#fff2;border-radius:99px;overflow:hidden}
.fill{height:100%;background:#fff;border-radius:99px}
.hrs{display:flex;align-items:flex-end;gap:3px;height:110px;padding-top:10px}
.hrs div{flex:1;background:#fff4;border-radius:3px 3px 0 0;min-height:4px}
.hrs div.pk{background:#1DB954}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip{background:#fff2;padding:7px 12px;border-radius:99px;font-size:13px;font-weight:700}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.card{background:#0004;border:1px solid #fff2;border-radius:14px;padding:14px}
.card b{display:block;font-size:24px;font-weight:900}
.card small{font-size:12px;opacity:.75}
.nav{position:absolute;inset:0;display:flex;z-index:5}
.nav div{flex:1;cursor:pointer}
.hint{position:absolute;bottom:12px;left:0;right:0;text-align:center;font-size:11px;opacity:.55;z-index:6;pointer-events:none}
.g0{background:radial-gradient(circle at 20% 20%,#1DB954,#0d3b26 60%,#09090b)}
.g1{background:radial-gradient(circle at 80% 15%,#8b5cf6,#3b0764 65%,#09090b)}
.g2{background:radial-gradient(circle at 20% 80%,#ec4899,#500724 65%,#09090b)}
.g3{background:radial-gradient(circle at 80% 75%,#f59e0b,#451a03 65%,#09090b)}
.g4{background:radial-gradient(circle at 30% 30%,#06b6d4,#083344 65%,#09090b)}
.g5{background:linear-gradient(155deg,#1DB954 0%,#121212 48%,#8b5cf6 100%)}
</style>
</head>
<body>
<div class="deck" id="deck">
  <div class="bars" id="bars"></div>
  <div class="nav"><div id="prev"></div><div id="next"></div></div>
  <div class="hint">Click left / right or use arrow keys</div>
</div>
<script>
const D = {{DATA}};
const fmt = n => Number(n).toLocaleString();
const hr = h => (h % 12 || 12) + (h < 12 ? " AM" : " PM");
const maxTool = Math.max(1, ...(D.top_tools[0] ? [D.top_tools[0][1]] : [1]));
const maxHr = Math.max(1, ...D.hours);
const persona = D.night_pct >= 20 ? "Night-Owl Modsmith" : "Daylight Builder";
const slides = [
  `<div class="tag">Antigravity Wrapped · ${D.year}</div>
   <h1>Your year in the agent seat.</h1>
   <div class="big">${fmt(D.total_convos)}</div>
   <p class="sub">conversations from <b>${D.first_date}</b> to <b>${D.last_date}</b>, with ${fmt(D.transcript_convos)} full transcripts logged.</p>`,
  `<div class="tag">By the numbers</div>
   <div class="big">${fmt(D.tool_calls)}</div>
   <h2>tool calls executed</h2>
   <div class="grid">
     <div class="card"><b>${fmt(D.prompts)}</b><small>Your prompts</small></div>
     <div class="card"><b>${fmt(D.responses)}</b><small>Agent turns</small></div>
     <div class="card"><b>${fmt(D.artifacts)}</b><small>Artifacts built</small></div>
     <div class="card"><b>${fmt(D.subagents)}</b><small>Subagents spawned</small></div>
   </div>`,
  `<div class="tag">Top toolkit</div>
   <h2>What you reached for most</h2>
   <div class="list">${D.top_tools.map(([k,v]) => `<div class="row"><span>${k}</span><div class="track"><div class="fill" style="width:${Math.round(100*v/maxTool)}%"></div></div><span>${fmt(v)}</span></div>`).join("")}</div>`,
  `<div class="tag">Clock & grind</div>
   <h2>Peak hour: ${hr(D.peak_hour)}</h2>
   <div class="hrs">${D.hours.map((v,i) => `<div class="${i===D.peak_hour?"pk":""}" style="height:${Math.max(5,Math.round(100*v/maxHr))}%" title="${hr(i)}: ${v}"></div>`).join("")}</div>
   <p class="sub"><b>${D.night_pct}%</b> of your activity happened between midnight and 5 AM. Biggest day: <b>${D.top_day[0]}</b> (${fmt(D.top_day[1])} steps).</p>`,
  `<div class="tag">Lore & obsessions</div>
   <h2>Longest run: ${fmt(D.longest[0])} steps</h2>
   <p class="sub">"${D.longest[1].replace(/</g,"&lt;")}"</p>
   <div class="chips">${D.top_words.map(([w,c]) => `<span class="chip">${w} · ${c}</span>`).join("")}</div>
   <p class="sub">Agent catchphrases: ${D.phrases.map(([p,c]) => `"${p}" (${c}×)`).join(" · ")}</p>`,
  `<div class="tag">2026 Archetype</div>
   <h1>${persona}</h1>
   <div class="grid">
     <div class="card"><b>${fmt(D.total_convos)}</b><small>Conversations</small></div>
     <div class="card"><b>${fmt(D.prompts)}</b><small>Prompts</small></div>
     <div class="card"><b>${fmt(D.tool_calls)}</b><small>Tool calls</small></div>
     <div class="card"><b>${D.active_days}d</b><small>Logged streak days</small></div>
   </div>
   <p class="sub">Top tool: <b>${D.top_tools[0]?.[0] || "N/A"}</b> · Errors survived: <b>${fmt(D.errors)}</b></p>`
];
const deck = document.getElementById("deck"), bars = document.getElementById("bars");
slides.forEach((h, i) => {
  const b = document.createElement("div"); b.className = "bar"; b.innerHTML = "<i></i>"; bars.appendChild(b);
  const s = document.createElement("div"); s.className = `slide g${i}`; s.innerHTML = h; deck.appendChild(s);
});
let idx = 0;
const show = n => {
  idx = (n + slides.length) % slides.length;
  document.querySelectorAll(".slide").forEach((s, i) => s.classList.toggle("on", i === idx));
  document.querySelectorAll(".bar").forEach((b, i) => { b.classList.toggle("done", i < idx); b.classList.toggle("on", i === idx); });
};
document.getElementById("prev").onclick = () => show(idx - 1);
document.getElementById("next").onclick = () => show(idx + 1);
onkeydown = e => { if (e.key === "ArrowRight" || e.key === " ") show(idx + 1); if (e.key === "ArrowLeft") show(idx - 1); };
show(0);
</script>
</body>
</html>
"""

def render(data):
    return HTML.replace("{{YEAR}}", str(data["year"])).replace("{{DATA}}", json.dumps(data))
