<!doctype html>
<html lang="ro">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>My Secret Santa wish list</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bagel+Fat+One&family=Bricolage+Grotesque:wght@400;600&display=swap&subset=cyrillic,latin-ext" rel="stylesheet">
<style>
:root{--night:#1a1030;--night2:#2a1a4a;--cran:#c2273d;--pink:#ff7ab8;--violet:#8a5be0;--gold:#e8b84a;--snow:#f7f3ec;--spruce:#1f6b5c;--kraft:#c9a27a;
--display:"Bagel Fat One","Trebuchet MS",sans-serif;--body:"Bricolage Grotesque",system-ui,sans-serif}
*{box-sizing:border-box}
html{background:var(--night);overflow-x:clip}
body{margin:0;min-height:100vh;color:var(--snow);font-family:var(--body);font-size:1.05rem;line-height:1.55;
background:radial-gradient(1200px 700px at 50% -10%,var(--night2),var(--night));overflow-x:hidden}
#snow{position:fixed;inset:0;pointer-events:none;z-index:0}
main{position:relative;z-index:1;max-width:1040px;margin:0 auto;padding:1.2rem 1.2rem 4rem}
.lang{display:flex;gap:.4rem;justify-content:flex-end}
.lang button{font:inherit;font-weight:600;background:transparent;color:var(--snow);border:2px solid rgba(247,243,236,.35);
border-radius:8px;padding:.25rem .7rem;cursor:pointer}
.lang button[aria-pressed="true"]{border-color:var(--pink);color:var(--pink)}
button:focus-visible{outline:3px solid var(--snow);outline-offset:4px}

.hero{display:flex;flex-direction:column;align-items:center;text-align:center}
.string{width:2px;height:60px;background:var(--gold);transform-origin:top;animation:sway 5s ease-in-out infinite}
.tag{position:relative;background:var(--snow);color:var(--night);padding:2.2rem 2rem 1.8rem;max-width:580px;
clip-path:polygon(9% 0,91% 0,100% 13%,100% 100%,0 100%,0 13%);transform-origin:top center;animation:sway 5s ease-in-out infinite}
.tag::before{content:"";position:absolute;top:.9rem;left:50%;width:16px;height:16px;margin-left:-8px;border-radius:50%;
background:var(--night);box-shadow:0 0 0 4px var(--gold)}
.tag h1{font-family:var(--display);font-weight:400;font-size:clamp(2.1rem,8vw,3.6rem);line-height:1.02;margin:1.2rem 0 .6rem;color:var(--cran)}
.tag p{margin:0}
.tag b{font-weight:600}
@keyframes sway{0%,100%{transform:rotate(-1.6deg)}50%{transform:rotate(1.6deg)}}

.note{max-width:620px;margin:2.6rem auto 0;padding:1.3rem 1.5rem;background:var(--kraft);color:var(--night);border-radius:4px;
transform:rotate(-.8deg);box-shadow:0 10px 24px rgba(0,0,0,.35);position:relative}
.note::before{content:"";position:absolute;top:-12px;left:50%;width:84px;height:24px;margin-left:-42px;background:var(--pink);opacity:.9;transform:rotate(2deg)}
.note p{margin:0;font-size:1.12rem;font-weight:600}

.bar{display:flex;flex-wrap:wrap;gap:.6rem;justify-content:center;margin:2.4rem 0 2.2rem}
.bar button{font:inherit;font-weight:600;border:2px solid var(--gold);background:transparent;color:var(--gold);
padding:.45rem 1rem;border-radius:999px;cursor:pointer}
.bar button[aria-pressed="true"]{background:var(--gold);color:var(--night)}
.bar .all{border-color:var(--pink);color:var(--pink)}

.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:2.6rem 1.6rem}
.gift{position:relative;display:block;aspect-ratio:1/1;cursor:pointer;-webkit-tap-highlight-color:transparent;user-select:none}
.gift[hidden]{display:none}
.gift:focus-visible{outline:3px solid var(--snow);outline-offset:6px}
.box{position:absolute;left:3%;right:3%;bottom:0;height:78%;background:var(--wrap);border-radius:6px;overflow:hidden;
box-shadow:0 14px 24px rgba(0,0,0,.4)}
.box::before{content:"";position:absolute;top:0;bottom:0;left:43%;width:14%;background:var(--ribbon);z-index:1}
.lid{position:absolute;left:0;right:0;top:8%;height:26%;background:var(--wrap);border-radius:6px;z-index:2;
box-shadow:0 6px 10px rgba(0,0,0,.3);transition:transform .7s cubic-bezier(.3,1.4,.5,1),opacity .5s .15s}
.lid::before{content:"";position:absolute;top:0;bottom:0;left:43%;width:14%;background:var(--ribbon)}
.lid::after{content:"";position:absolute;left:50%;top:-34px;width:70px;height:40px;margin-left:-35px;
background:radial-gradient(circle at 25% 60%,var(--ribbon) 0 17px,transparent 18px),radial-gradient(circle at 75% 60%,var(--ribbon) 0 17px,transparent 18px)}
.inside{position:absolute;inset:0;opacity:0;transition:opacity .4s .25s;z-index:3;background:var(--snow);
display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1rem;text-align:center;padding:1rem 1.1rem 1.3rem}
.ttl{font-weight:600;font-size:1.15rem;line-height:1.25;color:var(--night);user-select:none}
.buy{font-weight:600;font-size:1rem;color:var(--snow);background:var(--cran);border-radius:999px;padding:.55rem 1.15rem;
text-decoration:none;cursor:pointer;box-shadow:0 4px 12px rgba(194,39,61,.35)}
.buy:hover{background:#a81d31}
.buy:focus-visible{outline:3px solid var(--night);outline-offset:3px}
.gift.open .box::before{opacity:0}
.gift.open .inside{opacity:1}
.gift.open .lid{transform:translate(18%,-90%) rotate(14deg);opacity:0}
.gift:not(.open):hover .lid{transform:translateY(-8px)}
.hint{text-align:center;color:var(--kraft);margin:3rem 0 0}
.c{position:absolute;top:30%;left:50%;width:9px;height:14px;background:var(--col);z-index:4;pointer-events:none;animation:pop 1s ease-out forwards}
@keyframes pop{to{transform:translate(var(--x),var(--y)) rotate(var(--r));opacity:0}}
@media (prefers-reduced-motion:reduce){.string,.tag{animation:none}.lid,.inside{transition:none}.c{display:none}}
</style>
</head>
<body>
<canvas id="snow" aria-hidden="true"></canvas>
<main>
  <div class="lang" role="group" aria-label="Language">
    <button data-l="ro">RO</button><button data-l="en">EN</button><button data-l="ru">RU</button>
  </div>
  <header class="hero">
    <div class="string"></div>
    <div class="tag">
      <p data-k="from"></p>
      <h1>My Secret Santa wish list</h1>
      <p><b>Numele tău</b> · <span data-k="tap"></span></p>
    </div>
  </header>
  <div class="note"><p data-k="intro"></p></div>
  <div class="bar" id="bar" role="group"></div>
  <section class="grid" id="grid"></section>
  <p class="hint" data-k="end"></p>
</main>

<script>
const GIFTS = [{"url": "https://share.temu.com/Zn7aZsEm32B", "cat": "plush", "t": {"ro": "Plușul panda roșu", "en": "Red panda plush", "ru": "Плюшевая красная панда"}}, {"url": "https://share.temu.com/jxogOitmgbB", "cat": "plush", "t": {"ro": "Ursuleț mare de îmbrățișat, 60 cm", "en": "Huggable bear, 60 cm", "ru": "Большой мишка для объятий, 60 см"}}, {"url": "https://share.temu.com/4bSEPXfXJPB", "cat": "plush", "t": {"ro": "Pernuțe pisici", "en": "Kitty plushies", "ru": "Плюшевые котики"}}, {"url": "https://share.temu.com/rRgVKlxSMaB", "cat": "fun", "t": {"ro": "Unt, 4 oz", "en": "Sticks of butter", "ru": "Пачки масла"}}, {"url": "https://share.temu.com/mICDHpMVYFB", "cat": "squish", "t": {"ro": "Cub squishy cu fulgi de nea", "en": "Snowflake squishy cube", "ru": "Сквиши-кубик со снежинками"}}, {"url": "https://share.temu.com/t33RWGCA6JB", "cat": "squish", "t": {"ro": "Axolotl roz squishy", "en": "Pink axolotl squishy", "ru": "Розовый аксолотль-сквиши"}}, {"url": "https://share.temu.com/rsCEmGu7sOB", "cat": "mugs", "t": {"ro": "Căni pisică", "en": "Cat mugs", "ru": "Кружки-кошки"}}, {"url": "https://share.temu.com/kcvj8mQE5vB", "cat": "mugs", "t": {"ro": "Cană rățușcă cu pălărie", "en": "Duck mug with straw hat", "ru": "Кружка-утка в соломенной шляпке"}}, {"url": "https://share.temu.com/7oElc68FXkB", "cat": "flowers", "t": {"ro": "Buchet de flori eterne cu vază", "en": "Eternal flower bouquet with vase", "ru": "Букет вечных цветов с вазой"}}, {"url": "https://share.temu.com/k2qz1FEvHBB", "cat": "lights", "t": {"ro": "Lampă LED spirală", "en": "Spiral LED lamp", "ru": "Спиральная LED-лампа"}}, {"url": "https://share.temu.com/uZDtlrGHyGB", "cat": "lights", "t": {"ro": "Lampă cu apus de soare", "en": "Sunset projection lamp", "ru": "Лампа «закат»"}}, {"url": "https://share.temu.com/oV20FppdzWB", "cat": "flowers", "t": {"ro": "Trandafir etern în clopot de sticlă", "en": "Eternal rose in glass dome", "ru": "Вечная роза в стеклянном куполе"}}, {"url": "https://share.temu.com/Y1Z4tFSeXkB", "cat": "build", "t": {"ro": "Mașină sport neagră (set de construcție)", "en": "Black sports car building kit", "ru": "Чёрный спорткар-конструктор"}}];
const T = {"ro": {"from": "Pentru Secret Santa, de la", "tap": "atinge un cadou ca să-l deschizi", "intro": "Acestea sunt idei despre ce mi-ar plăcea să primesc; nu e nevoie să fie ceva identic. În plus, iubesc tot ce are legătură cu KUROMI și cu pisicuțele, și tot ce este drăgălaș.", "all": "Toate", "openAll": "Deschide tot", "open": "Cadoul", "buy": "Vezi pe Temu", "end": "Alege ceva din listă și Secret Santa-ul tău e gata. 🎅", "cats": {"plush": "Plușuri", "mugs": "Căni", "lights": "Lumini", "squish": "Squishy", "build": "Construcții", "flowers": "Flori", "fun": "Haioase"}}, "en": {"from": "For my Secret Santa, from", "tap": "tap a gift to unwrap it", "intro": "These are ideas of what I'd love to get. It doesn't have to be exactly the same. I also love anything with KUROMI or kitties, and anything cute.", "all": "All", "openAll": "Unwrap all", "open": "Gift", "buy": "View on Temu", "end": "Pick anything from the list and your Secret Santa is all set. 🎅", "cats": {"plush": "Plushies", "mugs": "Mugs", "lights": "Lights", "squish": "Squishy", "build": "Build kits", "flowers": "Flowers", "fun": "Just for fun"}}, "ru": {"from": "Для Тайного Санты, от", "tap": "нажми на подарок, чтобы развернуть", "intro": "Вот идеи того, что мне хотелось бы получить; необязательно что-то точно такое же. А ещё я обожаю всё, что связано с KUROMI и котиками, и вообще всё милое.", "all": "Все", "openAll": "Развернуть все", "open": "Подарок", "buy": "Смотреть на Temu", "end": "Выбери что-нибудь из списка, и твой Тайный Санта готов. 🎅", "cats": {"plush": "Мягкие игрушки", "mugs": "Кружки", "lights": "Светильники", "squish": "Сквиши", "build": "Конструкторы", "flowers": "Цветы", "fun": "Для смеха"}}};
const WRAPS = [["#c2273d","#e8b84a"],["#8a5be0","#ff7ab8"],["#1f6b5c","#f7f3ec"],["#ff7ab8","#8a5be0"],["#c9a27a","#c2273d"],["#2a3f8f","#e8b84a"]];
const grid = document.getElementById("grid"), bar = document.getElementById("bar");
let lang = "ro", filter = "all";

try { lang = localStorage.getItem("lang"); } catch (e) {}
if (!T[lang]) { const n = (navigator.language || "ro").slice(0, 2); lang = T[n] ? n : "ro"; }

/* cadouri: caseta se deschide la click; linkul Temu e înăuntru */
const items = GIFTS.map((w, i) => {
  const [wrap, ribbon] = WRAPS[i % WRAPS.length];
  const g = document.createElement("div");
  g.className = "gift"; g.tabIndex = 0; g.setAttribute("role", "button");
  g.setAttribute("aria-expanded", "false");
  g.style.setProperty("--wrap", wrap); g.style.setProperty("--ribbon", ribbon);
  const box = document.createElement("div"); box.className = "box";
  const ins = document.createElement("div"); ins.className = "inside";
  const ttl = document.createElement("span"); ttl.className = "ttl";
  const buy = document.createElement("a"); buy.className = "buy";
  buy.href = w.url; buy.target = "_blank"; buy.rel = "noopener";
  buy.addEventListener("click", e => e.stopPropagation());
  ins.append(ttl, buy); box.append(ins);
  const lid = document.createElement("div"); lid.className = "lid";
  g.append(box, lid);
  g.addEventListener("click", () => toggle(g));
  g.addEventListener("keydown", e => {
    if ((e.key === "Enter" || e.key === " ") && e.target === g) { e.preventDefault(); toggle(g); }
  });
  grid.append(g);
  return {g, ttl, buy, w};
});

/* filtre */
const cats = [...new Set(GIFTS.map(w => w.cat))];
const chips = ["all", ...cats].map(k => {
  const b = document.createElement("button"); b.type = "button"; b.dataset.f = k;
  b.addEventListener("click", () => { filter = k; applyFilter(); });
  bar.append(b); return b;
});
const allBtn = document.createElement("button"); allBtn.type = "button"; allBtn.className = "all";
allBtn.addEventListener("click", () => items.forEach(o => { if (!o.g.hidden && !o.g.classList.contains("open")) toggle(o.g, true); }));
bar.append(allBtn);

function applyFilter() {
  chips.forEach(b => b.setAttribute("aria-pressed", String(b.dataset.f === filter)));
  items.forEach(o => o.g.hidden = filter !== "all" && o.w.cat !== filter);
}

function applyLang() {
  const t = T[lang];
  document.documentElement.lang = lang;
  document.querySelectorAll("[data-k]").forEach(el => el.textContent = t[el.dataset.k]);
  chips.forEach(b => b.textContent = b.dataset.f === "all" ? t.all : t.cats[b.dataset.f]);
  allBtn.textContent = t.openAll;
  items.forEach((o, i) => {
    o.ttl.textContent = o.w.t[lang];
    o.buy.textContent = t.buy + " ↗";
    o.buy.setAttribute("aria-label", o.w.t[lang] + " — Temu");
    o.g.setAttribute("aria-label", t.open + " " + (i + 1) + ": " + o.w.t[lang]);
  });
  document.querySelectorAll(".lang button").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.l === lang)));
  try { localStorage.setItem("lang", lang); } catch (e) {}
}
document.querySelectorAll(".lang button").forEach(b => b.addEventListener("click", () => { lang = b.dataset.l; applyLang(); }));

function toggle(g, silent) {
  const open = g.classList.toggle("open");
  g.setAttribute("aria-expanded", String(open));
  if (open && !silent) confetti(g, g.style.getPropertyValue("--ribbon"));
}
function confetti(g, c1) {
  if (matchMedia("(prefers-reduced-motion:reduce)").matches) return;
  const cols = [c1, "#e8b84a", "#f7f3ec", "#ff7ab8"];
  for (let k = 0; k < 16; k++) {
    const s = document.createElement("span"); s.className = "c";
    s.style.setProperty("--col", cols[k % cols.length]);
    s.style.setProperty("--x", (Math.random() * 220 - 110) + "px");
    s.style.setProperty("--y", (-60 - Math.random() * 140) + "px");
    s.style.setProperty("--r", (Math.random() * 540 - 270) + "deg");
    g.append(s); setTimeout(() => s.remove(), 1000);
  }
}
applyLang(); applyFilter();

/* zăpadă */
(() => {
  if (matchMedia("(prefers-reduced-motion:reduce)").matches) return;
  const cv = document.getElementById("snow"), cx = cv.getContext("2d");
  let W, H; const flakes = [];
  const fit = () => { W = cv.width = innerWidth; H = cv.height = innerHeight; };
  fit(); addEventListener("resize", fit);
  for (let i = 0; i < 110; i++) flakes.push({x: Math.random() * innerWidth, y: Math.random() * innerHeight, r: Math.random() * 2.6 + .6, v: Math.random() * .9 + .3, d: Math.random() * 6.3});
  (function tick() {
    cx.clearRect(0, 0, W, H); cx.fillStyle = "rgba(247,243,236,.8)";
    flakes.forEach(f => { f.y += f.v; f.d += .012; f.x += Math.sin(f.d) * .5;
      if (f.y > H + 5) { f.y = -5; f.x = Math.random() * W; }
      cx.beginPath(); cx.arc(f.x, f.y, f.r, 0, 6.3); cx.fill(); });
    requestAnimationFrame(tick);
  })();
})();
</script>
</body>
</html>
