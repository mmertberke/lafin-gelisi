"""Yerel llama-server üzerinde veri setinden bağımsız çeviri üret."""
import argparse
import json
import time
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
API = "http://127.0.0.1:18089"
PROMPT = "Translate the following segment into English, without additional explanation."


def request(path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = Request(API + path, data=data, headers={"Content-Type": "application/json"})
    with urlopen(req, timeout=600) as response:
        return json.load(response)


def run(output_path, dataset):
    props = request("/props")
    if Path(props["model_path"]).resolve() != ROOT / ".local-model/bilge-Q4_K_M.gguf":
        raise RuntimeError("Beklenen model yüklenmedi.")
    cases = json.loads(dataset.read_text())
    inputs = {}
    ids = {}
    for case in cases:
        phrase = case["ifade"]
        ids.setdefault(phrase, f"I{len([k for k in inputs if inputs[k] is None])+1:02}")
        if "id" in case:
            ids[f'— {case["baglam"]}\n— {phrase}'] = case["id"]
        inputs.setdefault(phrase, None)
        inputs[f'— {case["baglam"]}\n— {phrase}'] = case.get("hedef_ton", case.get("ton"))
    results = []
    for source, tone in inputs.items():
        start = time.monotonic()
        reply = request("/v1/chat/completions", {
            "messages": [
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": f"{PROMPT}\n\n{source}"},
            ],
            "temperature": 0, "max_tokens": 128, "seed": 42,
        })
        choice = reply["choices"][0]
        results.append({"girdi": source, "beklenen_ton": tone,
                        "ceviri": choice["message"]["content"], "bitis": choice["finish_reason"],
                        "sure_sn": round(time.monotonic() - start, 2)})
        if dataset.name == "diyaloglar.json":
            results[-1]["id"] = ids[source]
        print(results[-1], flush=True)
    output = {"model": "emreseyhan/es-Bilge-gemma3-27b-translate-GGUF",
              "sha256": "037df9df1cdbd9f3fdd250e4da691a525b276e0e6f5b9181eaf476c8cd74ddf5",
              "nicemleme": "Q4_K_M", "llama_cpp": "b13171", "sonuclar": results}
    output_path.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cikti", type=Path, default=ROOT / "ceviri_sonuclari.json")
    parser.add_argument("--veri", type=Path, default=ROOT / "pilot.json")
    args = parser.parse_args()
    run(args.cikti, args.veri)
