// Spreads are just data: add a new one by adding an entry with position labels.
const SPREADS = {
  one:   { label: "One card",                      positions: ["Your card"] },
  three: { label: "Past, present, future",         positions: ["Past", "Present", "Future"] },
  advice:{ label: "Situation, challenge, advice",  positions: ["Situation", "Challenge", "Advice"] },
};

const $ = (id) => document.getElementById(id);
const spreadSel = $("spread"), table = $("table"), status = $("status");
const drawBtn = $("draw"), revealBtn = $("reveal");
let deck = [];

for (const [key, s] of Object.entries(SPREADS)) {
  spreadSel.add(new Option(s.label, key));
}
spreadSel.value = "three";

// Fisher-Yates shuffle (unbiased, unlike sort(() => Math.random() - 0.5)).
function shuffle(arr) {
  const a = [...arr];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

function el(tag, cls, text) {
  const e = document.createElement(tag);
  if (cls) e.className = cls;
  if (text) e.textContent = text;
  return e;
}

function buildSlot(label, card, reversed) {
  const slot = el("div", "slot");
  slot.append(el("h2", "", label));

  const btn = el("button", "card");
  btn.type = "button";
  btn.setAttribute("aria-label", `${label}: face-down card. Press to reveal.`);

  const inner = el("div", "inner");
  inner.append(el("div", "back"));

  const face = el("div", "face" + (reversed ? " is-reversed" : ""));
  if (card.image) {
    // Art mode: once you fill in "image" in cards.json, the picture appears here.
    const art = el("div", "art");
    const img = new Image();
    img.src = card.image;
    img.alt = card.name;
    art.append(img);
    face.append(art);
  } else {
    // Text mode.
    face.append(el("div", "name", card.name));
    if (reversed) face.append(el("div", "tag", "Reversed"));
  }
  inner.append(face);
  btn.append(inner);

  const meaning = el("div", "meaning");
  meaning.hidden = true;
  meaning.append(
    el("strong", "", card.name),
    el("span", "tag", reversed ? "Reversed" : "Upright"),
    el("p", "", reversed ? card.reversed : card.upright)
  );

  btn.addEventListener("click", () => {
    btn.classList.add("flipped");
    btn.setAttribute("aria-label", `${label}: ${card.name}${reversed ? ", reversed" : ""}`);
    meaning.hidden = false;
    updateReveal();
  });

  slot.append(btn, meaning);
  return slot;
}

function updateReveal() {
  const left = table.querySelectorAll(".card:not(.flipped)").length;
  revealBtn.hidden = left === 0;
  if (left === 0) status.textContent = "Your reading is complete.";
  else status.textContent = "Click each card to turn it over.";
}

function draw() {
  const spread = SPREADS[spreadSel.value];
  const hand = shuffle(deck).slice(0, spread.positions.length);
  table.replaceChildren(
    ...spread.positions.map((label, i) => buildSlot(label, hand[i], Math.random() < 0.5))
  );
  updateReveal();
}

drawBtn.addEventListener("click", draw);
revealBtn.addEventListener("click", () => {
  table.querySelectorAll(".card:not(.flipped)").forEach((c) => c.click());
});

fetch("cards.json")
  .then((r) => r.json())
  .then((data) => { deck = data; drawBtn.disabled = false; })
  .catch(() => {
    drawBtn.disabled = true;
    status.textContent = "Couldn't load cards.json. Run this through a web server (see README) rather than opening the file directly.";
  });
drawBtn.disabled = true;

// Alternate the epigraph on each visit. Add more lines to the list and they will rotate too.
const EPIGRAPHS = [
  "Will the strands binding your fate, interwoven with others, fray?",
  "What threads bind your fate to others'?",
];
(function () {
  let i;
  try {
    const last = parseInt(localStorage.getItem("epigraphIndex"), 10);
    i = Number.isNaN(last) ? Math.floor(Math.random() * EPIGRAPHS.length) : (last + 1) % EPIGRAPHS.length;
    localStorage.setItem("epigraphIndex", i);
  } catch (e) {
    i = Math.floor(Math.random() * EPIGRAPHS.length); // storage blocked: pick at random
  }
  document.getElementById("epigraph-line").textContent = EPIGRAPHS[i];
})();
