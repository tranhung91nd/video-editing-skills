"""Dựng edit.json từ sync.json: mốc thời gian lấy từ chính từ được nói trong words.json.

Dùng: python3 chu_vang_sync.py <job_dir>
Đọc <job>/sync.json + <job>/analysis/words.json, ghi <job>/edit.json.

Trong sync.json, thay cho số giây, mỗi mốc là một cụm từ đúng như Whisper chép (không phân biệt hoa thường, dấu câu):
  "at"   : cụm từ lúc phần tử bắt đầu (hero/sub/brand/cta/card/pip)
  "kw"   : (hero) cụm từ chứa từ khoá -> từ khoá bật lên đúng lúc nói
  "bot"  : (hero) cụm từ của dòng dưới; mảng nếu bottom là danh sách
  "at2"  : (sub) cụm từ đầu dòng 2
  "until": cụm từ kết thúc (mặc định: phần tử kế tiếp cùng lớp bắt đầu)
  items[].at : cụm từ lúc mục hiện
  "splits": danh sách cụm từ để chia đoạn giữ (đổi cỡ cảnh xen kẽ)
Cụm từ tìm lần lượt theo thứ tự trong file, sau mốc của phần tử trước.
"""
import json, re, sys, unicodedata
from pathlib import Path

LEAD = 0.08  # chữ hiện sớm hơn tiếng một chút cho cảm giác khớp
RATE = 0.77
FPS = 30

job = Path(sys.argv[1])
spec = json.load(open(job / "sync.json"))
words = json.load(open(job / "analysis/words.json"))
norm = lambda s: re.sub(r"[^\w]", "", unicodedata.normalize("NFC", s).lower())
toks = [norm(w["w"]) for w in words]


def find(phrase, after=0.0):
    p = [norm(x) for x in phrase.split() if norm(x)]
    for i in range(len(words)):
        if words[i]["start"] < after - 0.05:
            continue
        if toks[i : i + len(p)] == p:
            return words[i]["start"], words[i + len(p) - 1]["end"]
    sys.exit(f"Không tìm thấy cụm '{phrase}' sau {after:.2f}s")


cuts = json.load(open(job / "analysis/cuts.json"))
cuts = cuts.get("keep", cuts) if isinstance(cuts, dict) else cuts


def out_t(t):
    acc = 0.0
    for c in cuts:
        if t < c["start"]:
            return acc
        if t <= c["end"]:
            return acc + t - c["start"]
        acc += c["end"] - c["start"]
    return acc


frames = lambda a, b: max(0, round((out_t(b) - out_t(a)) * FPS))
spoken_end = lambda a, b: max([w["end"] for w in words if a <= w["start"] < b] or [b])

cursor = 0.0
caps, ins = [], []
for e in spec["elements"]:
    e = dict(e)
    s, _ = find(e.pop("at"), cursor)
    cursor = s
    e["t"] = round(s - LEAD, 2)
    if "until" in e:
        e["end"] = round(find(e.pop("until"), s)[0] - LEAD, 2)
    if e["type"] == "hero":
        if "kw" in e:
            e["dk"] = frames(e["t"], find(e.pop("kw"), s)[0] - LEAD)
        if "bot" in e:
            b = e.pop("bot")
            e["db"] = [frames(e["t"], find(x, s)[0] - LEAD) for x in b] if isinstance(b, list) else frames(e["t"], find(b, s)[0] - LEAD)
    if e["type"] == "sub" and "at2" in e:
        e["_s2"] = find(e.pop("at2"), s)[0]
    for it in e.get("items", []):
        if isinstance(it.get("at"), str):
            it["at"] = round(find(it["at"], s)[0] - LEAD, 2)
    (ins if e["type"] in ("card", "compare", "proof", "pip", "broll") else caps).append(e)

last = cuts[-1]["end"]
full = [i for i in ins if i["type"] in ("card", "compare", "proof")]
for e in caps:
    nxt = [x["t"] for x in caps + full if x["t"] > e["t"] + 0.01]
    e.setdefault("end", round(min(nxt + [last]) - 0.03, 2))
    if e["type"] == "sub" and "r1" not in e:
        n1, n2 = len(e["line1"]), len(e.get("line2", ""))
        s2 = e.pop("_s2", None)
        if s2 is not None:
            e["d2"] = frames(e["t"], s2 - LEAD)
            e["r1"] = round(min(RATE, n1 / max(1, e["d2"])), 3)
            e["r2"] = round(min(RATE, n2 / max(1, frames(s2, spoken_end(s2, e["end"] + LEAD)))), 3)
        else:
            e["r1"] = round(min(RATE, n1 / max(1, frames(e["t"], spoken_end(e["t"], e["end"] + LEAD)))), 3)
for e in full:
    nxt = [x["t"] for x in caps + full if x["t"] > e["t"] + 0.01]
    e.setdefault("end", round(min(nxt + [last]) - 0.03, 2))
for e in caps:
    shown = e["end"] - e["t"] - e.get("dk", 0) / FPS
    if shown < 1.0:
        print(f"Cảnh báo: '{e.get('main') or e.get('line1')}' chỉ hiện {shown:.1f}s sau khi bật, nên gộp hoặc dời phần tử kế tiếp")
pips = [i for i in ins if i["type"] in ("pip", "broll")]
for e in pips:
    nxt = [x["t"] for x in pips + full if x["t"] > e["t"] + 0.01]
    e.setdefault("end", round(min(nxt + [last]), 2))

pts = [find(p)[0] for p in spec.get("splits", [])]
split = []
for c in cuts:
    a = c["start"]
    for p in sorted(pts):
        if c["start"] + 1 < p < c["end"] - 1:
            split.append({"start": a, "end": p}); a = p
    split.append({"start": a, "end": c["end"]})

out = {k: v for k, v in spec.items() if k not in ("elements", "splits")}
out.update(cuts=split, captions=caps, inserts=ins)
json.dump(out, open(job / "edit.json", "w"), ensure_ascii=False, indent=1)
print(f"{len(caps)} chữ, {len(ins)} chèn -> {job / 'edit.json'}")
