"""Sabit pilot girdileri için bağlamsız ve bağlamlı yanıtları karşılaştır."""
import argparse
import json
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def score(path, cases):
    rows = json.loads(path.read_text())["sonuclar"]
    by_input = {row["girdi"]: row for row in rows}
    expected = {case["ifade"] for case in cases}
    expected.update(f'— {c["baglam"]}\n— {c["ifade"]}' for c in cases)
    if set(by_input) != expected or len(rows) != len(expected):
        raise ValueError(f"{path}: Eksik, yinelenen veya beklenmeyen girdi.")
    changed = 0
    for case in cases:
        phrase = case["ifade"]
        baseline = by_input[phrase]["ceviri"].strip()
        source = f'— {case["baglam"]}\n— {phrase}'
        row = by_input[source]
        lines = row["ceviri"].strip().splitlines()
        if len(lines) != 2 or not all(line.startswith("— ") for line in lines):
            raise ValueError(f"{source}: İki konuşma satırı ayrıştırılamadı.")
        response = lines[1][2:].strip()
        if not baseline or not response:
            raise ValueError("Boş hedef ifade.")
        different = baseline != response
        changed += different
        print(f"{phrase} | {case['ton']} | {baseline} → {response}")
    if any(row["bitis"] != "stop" for row in rows):
        raise ValueError("Tamamlanmamış model yanıtı.")
    median = statistics.median(row["sure_sn"] for row in rows)
    print(f"Hedef yanıtı değişen bağlam: {changed}/{len(cases)}. Medyan süre: {median:.2f} sn.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", type=Path, nargs="*", default=[ROOT / "ceviri_sonuclari.json"])
    cases = json.loads((ROOT / "pilot.json").read_text())
    for path in parser.parse_args().runs:
        print(path.name)
        score(path, cases)
