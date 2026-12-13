const el = id => document.getElementById(id);
async function load(file) {
  const response = await fetch(file);
  if (!response.ok) throw new Error(file);
  return response.json();
}
async function start() {
  const [pilot, data] = await Promise.all([load("pilot.json"), load("ceviri_sonuclari.json")]);
  const results = new Map(data.sonuclar.map(row => [row.girdi, row.ceviri]));
  let round = 0;
  let score = 0;
  function show() {
    const item = pilot[round];
    const source = "— " + item.baglam + "\n— " + item.ifade;
    const baseline = results.get(item.ifade);
    const translation = results.get(source);
    const lastLine = translation.split("\n").at(-1).replace(/^—\s*/, "");
    const changed = baseline !== lastLine;
    el("status").textContent = "Diyalog " + (round + 1) + " / " + pilot.length;
    el("dialog").textContent = source;
    el("question").textContent = "BİLGE tek başına “" + item.ifade + "” için “" + baseline + "” dedi. Bu konuşmada son cümleyi nasıl çevirmiş olabilir?";
    el("options").replaceChildren();
    el("feedback").textContent = "";
    el("translation").hidden = true;
    el("next").hidden = true;
    for (const [guess, label] of [[false, "Aynı ifadeyi kullandı"], [true, "Farklı bir ifade kullandı"]]) {
      const button = document.createElement("button");
      button.textContent = label;
      button.onclick = () => {
        for (const option of el("options").children) option.disabled = true;
        const correct = guess === changed;
        if (correct) score++;
        el("feedback").textContent = (correct ? "Doğru tahmin. " : "Modelin seçimi farklıydı. ") + "BİLGE’nin tam çevirisi";
        el("translation").textContent = translation;
        el("translation").hidden = false;
        const last = round === pilot.length - 1;
        if (last) el("status").textContent = score + " / " + pilot.length + " doğru tahmin";
        el("next").textContent = last ? "Yeniden oyna" : "Sonraki diyalog";
        el("next").hidden = false;
      };
      el("options").append(button);
    }
  }
  el("next").onclick = () => {
    round = (round + 1) % pilot.length;
    if (!round) score = 0;
    show();
    el("options").firstElementChild.focus();
  };
  show();
}
start().catch(() => { el("status").textContent = "Diyaloglar yüklenemedi. Sayfayı yenileyerek tekrar dene."; });
