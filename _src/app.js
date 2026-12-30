/* =========================================================
   Tanam Rumput — site script (shared by all three languages).
   Edit here, then run:  python _src/build.py
   LANG and ROOT are filled in by the build for each page.
   ========================================================= */
const LANG = "__LANG__";   // "ms" | "en" | "zh"
const ROOT = "__ROOT__";   // "" for the BM home page, "../" for /en/ and /zh/

const BUSINESS = {
  name: "Tanam Rumput",
  whatsapp: "60196076000"   // country code + number, digits only
};

// Prices are RM per piece (1 piece = 1 ft x 2 ft = 2 sq ft).
// price = supply only, install = supply + planting.
const GRASSES = [
  { id: "cow", price: 1.70, install: 3.50, photo: "img/cow.jpg", servicePhoto: "img/home-1.jpg",
    name: { en: "Cow Grass", ms: "Rumput Karpet", zh: "牛草" },
    tag: { en: "Best value", ms: "Paling jimat", zh: "最实惠" },
    desc: {
      en: "Broad-leaf, hardy and forgiving. The go-to choice for large yards, roadsides and shaded corners.",
      ms: "Berdaun lebar, tahan lasak dan mudah dijaga. Pilihan utama untuk halaman luas, tepi jalan dan kawasan teduh.",
      zh: "叶片宽大，耐用又好照顾。大面积庭院、路边和阴凉角落的首选。" },
    meta: [{ en: "Shade OK", ms: "Tahan teduh", zh: "耐阴" }, { en: "Low care", ms: "Mudah dijaga", zh: "容易照顾" }] },
  { id: "pearl", price: 2.60, install: 4.60, photo: "img/pearl.jpg", servicePhoto: "img/home-2.jpg",
    name: { en: "Pearl Grass", ms: "Rumput Mutiara", zh: "珍珠草" },
    tag: { en: "Popular", ms: "Popular", zh: "热门" },
    desc: {
      en: "Short, rounded leaves that grow slowly and stay neat. Great for home gardens with partial shade.",
      ms: "Daun pendek dan bulat, tumbuh perlahan dan sentiasa kemas. Sesuai untuk taman rumah yang separa teduh.",
      zh: "叶片短而圆，生长缓慢，常保整齐。适合半阴的住家花园。" },
    meta: [{ en: "Slow growing", ms: "Tumbuh perlahan", zh: "生长缓慢" }, { en: "Shade OK", ms: "Tahan teduh", zh: "耐阴" }] },
  { id: "japanese", price: 4.50, install: 6.60, photo: "img/japanese.jpg", servicePhoto: "img/home-3.jpg",
    name: { en: "Japanese Grass", ms: "Rumput Jepun", zh: "日本草" },
    tag: { en: "Premium", ms: "Premium", zh: "高级" },
    desc: {
      en: "Fine, dense blades that form a soft carpet. Loves full sun and rewards regular trimming.",
      ms: "Daun halus dan padat, membentuk hamparan lembut seperti permaidani. Suka matahari penuh dan lebih cantik jika kerap dipotong.",
      zh: "叶片细密，形成柔软如地毯的草坪。喜欢充足日照，常修剪更美观。" },
    meta: [{ en: "Full sun", ms: "Matahari penuh", zh: "全日照" }, { en: "Fine leaf", ms: "Daun halus", zh: "叶片细" }] },
  { id: "philippine", price: 2.60, install: 4.60, photo: "img/philippine.jpg", servicePhoto: "img/job-3.jpg",
    name: { en: "Philippine Grass", ms: "Rumput Filipina", zh: "菲律宾草" },
    tag: { en: "Soft feel", ms: "Lembut", zh: "触感柔软" },
    desc: {
      en: "Medium-fine texture with a lush look. A balanced pick between cost, comfort and appearance.",
      ms: "Daun sederhana halus dan nampak subur. Pilihan seimbang dari segi harga, keselesaan dan rupa.",
      zh: "叶片中等细致，看起来茂盛。在价格、舒适度和外观之间取得平衡。" },
    meta: [{ en: "Full sun", ms: "Matahari penuh", zh: "全日照" }, { en: "Barefoot friendly", ms: "Selesa dipijak", zh: "赤脚舒适" }] }
];

const B = BUSINESS.name;
const S = {
  en: {
    supplyOnly: "Supply only", supplyPlant: "Supply & planting", piece: "piece", pieces: "pieces",
    unitNote: "1 piece = 1 ft × 2 ft (2 sq ft)", ask: "Ask on WhatsApp", sqft: "sq ft",
    illus: "Illustrative photo", svcAlt: "Lawn planted with turf at a home",
    svcIncl: "Grass, ground levelling, sand and planting included.",
    svcTitle: n => `${n}: supply & planting`,
    hello: `Hi ${B}, I'd like a quote for turf.`,
    interested: n => `Hi ${B}, I'm interested in ${n}. Can I get a quote?`,
    quotePlant: n => `Hi ${B}, I'd like a quote for supply & planting of ${n}.`,
    est: (n, dims, sqft, pcs, mode, total) => `Hi ${B}, I'd like a quote:\n• Grass: ${n}\n• Area: ${dims} (~${sqft} sq ft, ${pcs} pieces)\n• ${mode}\n• Website estimate: ${total}`
  },
  ms: {
    supplyOnly: "Bekal sahaja", supplyPlant: "Bekal & tanam", piece: "keping", pieces: "keping",
    unitNote: "1 keping = 1 kaki × 2 kaki (2 kaki persegi)", ask: "Tanya di WhatsApp", sqft: "kaki persegi",
    illus: "Gambar hiasan", svcAlt: "Laman rumah yang ditanam rumput",
    svcIncl: "Termasuk rumput, kerja meratakan tanah, pasir dan upah tanam.",
    svcTitle: n => `Bekal & tanam ${n}`,
    hello: `Hai ${B}, saya nak minta sebut harga rumput.`,
    interested: n => `Hai ${B}, saya berminat dengan ${n}. Boleh saya dapatkan sebut harga?`,
    quotePlant: n => `Hai ${B}, saya nak minta sebut harga bekal & tanam ${n}.`,
    est: (n, dims, sqft, pcs, mode, total) => `Hai ${B}, saya nak minta sebut harga:\n• Rumput: ${n}\n• Keluasan: ${dims} (~${sqft} kaki persegi, ${pcs} keping)\n• ${mode}\n• Anggaran dari laman web: ${total}`
  },
  zh: {
    supplyOnly: "只供应草皮", supplyPlant: "供应与种植", piece: "片", pieces: "片",
    unitNote: "1 片 = 1 尺 × 2 尺（2 平方尺）", ask: "WhatsApp 询问", sqft: "平方尺",
    illus: "示意图", svcAlt: "住家庭院铺种草皮",
    svcIncl: "包含草皮、整地、铺沙和种植工钱。",
    svcTitle: n => `${n}：供应与种植`,
    hello: `您好 ${B}，我想询问草皮报价。`,
    interested: n => `您好 ${B}，我对${n}有兴趣，可以给我报价吗？`,
    quotePlant: n => `您好 ${B}，我想询问${n}的供应与种植报价。`,
    est: (n, dims, sqft, pcs, mode, total) => `您好 ${B}，我想询问报价：\n• 草种：${n}\n• 面积：${dims}（约 ${sqft} 平方尺，${pcs} 片）\n• ${mode}\n• 网站估价：${total}`
  }
}[LANG];

/* ================= Site logic ================= */
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const rm = n => "RM " + n.toLocaleString("en-MY", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const waLink = text => `https://wa.me/${BUSINESS.whatsapp}?text=${encodeURIComponent(text)}`;
const others = g => ["ms", "en", "zh"].filter(l => l !== LANG).map(l => g.name[l]).join(" · ");

function card(photo, alt, badge, body) {
  return `<article class="card">
    <div class="swatch has-photo" role="img" aria-label="${alt}" style="background-image:url('${ROOT}${photo}')">${badge}</div>
    <div class="card-body">${body}</div>
  </article>`;
}

function renderGrasses() {
  $("#grass-grid").innerHTML = GRASSES.map(g => card(g.photo, `${g.name.en} (${g.name.ms}, ${g.name.zh})`,
    `<span class="tag">${g.tag[LANG]}</span>`,
    `<h3>${g.name[LANG]} <small class="alt">· ${others(g)}</small></h3>
     <div class="meta">${g.meta.map(m => `<span>${m[LANG]}</span>`).join("")}</div>
     <p>${g.desc[LANG]}</p>
     <div class="price"><small>${S.supplyOnly}</small><span><b>${rm(g.price)}</b> <small>/ ${S.piece}</small></span></div>
     <small class="unit">${S.unitNote}</small>
     <a class="btn btn-dark card-wa" target="_blank" rel="noopener" href="${waLink(S.interested(g.name[LANG]))}">${S.ask}</a>`)).join("");
  $("#c-grass").innerHTML = GRASSES.map(g => `<option value="${g.id}">${g.name[LANG]} — ${rm(g.price)}</option>`).join("");
}

function renderServices() {
  $("#service-grid").innerHTML = GRASSES.map(g => card(g.servicePhoto, S.svcAlt,
    `<span class="hiasan">${S.illus}</span>`,
    `<h3>${S.svcTitle(g.name[LANG])}</h3>
     <p>${S.svcIncl}</p>
     <div class="price"><small>${S.supplyPlant}</small><span><b>${rm(g.install)}</b> <small>/ ${S.piece}</small></span></div>
     <small class="unit">${S.unitNote}</small>
     <a class="btn btn-dark card-wa" target="_blank" rel="noopener" href="${waLink(S.quotePlant(g.name[LANG]))}">${S.ask}</a>`)).join("");
}

function calc() {
  const g = GRASSES.find(x => x.id === $("#c-grass").value) || GRASSES[0];
  const len = parseFloat($("#c-len").value) || 0, wid = parseFloat($("#c-wid").value) || 0;
  const unit = $("#c-unit").value;
  const sqft = Math.ceil(len * wid * (unit === "m" ? 10.7639 : 1) * 1.05);
  const pieces = Math.ceil(sqft / 2);
  const inst = $("#c-install").value === "1";
  const rate = inst ? g.install : g.price;
  const total = pieces * rate;
  $("#r-area").textContent = sqft ? `${sqft.toLocaleString()} ${S.sqft}` : "–";
  $("#r-turf").textContent = sqft ? pieces.toLocaleString() : "–";
  $("#r-inst").textContent = rm(rate);
  $("#r-total").textContent = sqft ? rm(total) : "–";
  $("#calc-wa").href = waLink(S.est(g.name[LANG], `${len} x ${wid} ${unit}`, sqft, pieces, inst ? S.supplyPlant : S.supplyOnly, rm(total)));
}

$("#year").textContent = new Date().getFullYear();
$$("[data-wa]").forEach(a => { a.href = waLink(S.hello); a.target = "_blank"; a.rel = "noopener"; });
renderGrasses(); renderServices(); calc();
$("#calc-form").addEventListener("input", calc);
