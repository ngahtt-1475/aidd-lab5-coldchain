#!/usr/bin/env python3
"""swp-scorer: tính SWP từ Scope × Complexity, chọn mẫu kiểm, áp quyết định PL, xuất HTML.
Dùng: python3 score.py <backlog.json> <out.html>
backlog.json: {"epics":[...], "items":[{key,parent,title,spec,scope,complexity,star,review?:{swp,reason}}...]}
"""
import json, sys, html

SWP_MAP = {1: 1, 2: 2, 3: 3, 4: 5, 6: 8, 9: 13}
HOURS = {1: 3, 2: 6, 3: 10, 5: 16, 8: 26, 13: 40}
RISK_WORDS = ("chung", "timeline", "đồng thời", "quy tắc", "ngắt")


def score(data):
    items = data["items"]
    for it in items:
        if not it.get("scope"):
            continue
        it["swp_skill"] = SWP_MAP[it["scope"] * it["complexity"]]
        why = []
        if it["swp_skill"] >= 8: why.append("SWP≥8")
        if it.get("star"): why.append("★ giờ lái 2024")
        if (it["scope"] == 1 or it["complexity"] == 1) and any(w in it["title"].lower() for w in RISK_WORDS):
            why.append("nghi chấm thấp")
        it["sample"] = "; ".join(why)
        rv = it.get("review")
        it["swp"] = rv["swp"] if rv else it["swp_skill"]
        it["hours"] = HOURS[it["swp"]]
        if it["swp"] > 8:
            raise SystemExit(f"{it['key']} = {it['swp']} SWP > 8: phải tách sub-issue")
    # cha = tổng con (đệ quy, từ dưới lên)
    by = {it["key"]: it for it in items}
    def total(key):
        kids = [i for i in items if i["parent"] == key]
        if not kids:
            return by[key]["swp"], by[key]["hours"]
        s = h = 0
        for k in kids:
            a, b = total(k["key"]); s += a; h += b
        if key in by:
            by[key]["swp"], by[key]["hours"] = s, h
        return s, h
    for e in data["epics"]:
        e["swp"], e["hours"] = total(e["key"])
        e["n_leaf"] = sum(1 for i in items if i.get("scope") and i["key"].split(".")[0] == e["key"][1:])
    return data


def render(data, title="Báo cáo chấm SWP — backlog LAB-5 (Product B)"):
    E = html.escape
    leaves = [i for i in data["items"] if i.get("scope")]
    sample = [i for i in leaves if i["sample"]]
    changed = [i for i in sample if i.get("review") and i["review"]["swp"] != i["swp_skill"]]
    rows = "".join(
        f"<tr class='{'s' if i['sample'] else ''}'><td>#{i.get('number','')}</td><td>{E(i['key'])}</td><td>{E(i['title'])}</td>"
        f"<td class=n>{i['scope']}</td><td class=n>{i['complexity']}</td><td class=n>{i['swp_skill']}</td>"
        f"<td class=n><b>{i['swp']}</b></td><td class=n>{i['hours']}</td><td>{E(i['sample'])}</td></tr>" for i in leaves)
    srows = "".join(
        f"<tr><td>#{i.get('number','')}</td><td>{E(i['title'])}</td><td>{i['scope']} × {i['complexity']} → {i['swp_skill']}</td>"
        f"<td><b>{'Sửa → ' + str(i['swp']) if i.get('review') and i['review']['swp'] != i['swp_skill'] else 'Giữ ' + str(i['swp'])}</b></td>"
        f"<td>{E(i['review']['reason']) if i.get('review') else E(i.get('keep_reason', ''))}</td></tr>" for i in sample)
    erows = "".join(f"<tr><td>#{e.get('number','')}</td><td>{E(e['title'])}</td><td class=n>{e['n_leaf']}</td><td class=n>{e['swp']}</td><td class=n>{e['hours']}</td></tr>" for e in data["epics"])
    tot_s = sum(i["swp"] for i in leaves); tot_h = sum(i["hours"] for i in leaves)
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><style>
body{{font:14px/1.5 system-ui,-apple-system,'Segoe UI',sans-serif;margin:24px auto;max-width:1200px;padding:0 16px;color:#1f1f1f}}
h1{{font-size:22px}} h2{{font-size:17px;margin-top:28px}} table{{border-collapse:collapse;width:100%;margin:8px 0}}
th,td{{border-bottom:1px solid #e5e5e5;padding:5px 8px;text-align:left;vertical-align:top}} th{{background:#f5f5f5;position:sticky;top:0}}
td.n{{text-align:right;font-variant-numeric:tabular-nums}} td:first-child,th:first-child{{white-space:nowrap}} tr.s td:first-child{{border-left:3px solid #257de0}}
.k{{display:inline-block;margin:0 16px 8px 0;padding:10px 14px;background:#f5f5f5;border-radius:6px}} .k b{{font-size:20px;display:block}}
code{{background:#f2f2f2;padding:1px 4px;border-radius:3px}}
</style></head><body>
<h1>{E(title)}</h1>
<p>Skill: <code>skills/swp-scorer</code> · SWP = map(Scope × Complexity) {{1,2,3,4→5,6→8,9→13}} · giờ theo bảng 1→3h, 2→6h, 3→10h, 5→16h, 8→26h · issue lá ≤ 8 SWP.</p>
<div><span class=k>Issue lá<b>{len(leaves)}</b></span><span class=k>Tổng SWP (đã review)<b>{tot_s}</b></span><span class=k>Tổng giờ<b>{tot_h}</b></span>
<span class=k>Mẫu skill chọn<b>{len(sample)}</b></span><span class=k>PL sửa<b>{len(changed)}</b></span></div>
<h2>1. Mẫu skill chọn để người kiểm</h2>
<table><tr><th>Issue</th><th>Tiêu đề</th><th>Skill chấm (S × C → SWP)</th><th>PL chốt</th><th>Lý do</th></tr>{srows}</table>
<h2>2. Tổng theo epic</h2>
<table><tr><th>Epic</th><th>Tên</th><th>Issue lá</th><th>SWP</th><th>Giờ</th></tr>{erows}
<tr><th></th><th>Tổng</th><th class=n>{len(leaves)}</th><th class=n>{tot_s}</th><th class=n>{tot_h}</th></tr></table>
<h2>3. Toàn bộ issue lá</h2><p>Viền xanh bên trái = thuộc mẫu kiểm.</p>
<table><tr><th>#</th><th>Key</th><th>Tiêu đề</th><th>Scope</th><th>Complexity</th><th>SWP skill</th><th>SWP chốt</th><th>Giờ</th><th>Lý do chọn mẫu</th></tr>{rows}</table>
</body></html>"""


if __name__ == "__main__":
    d = score(json.load(open(sys.argv[1], encoding="utf-8")))
    open(sys.argv[2], "w", encoding="utf-8").write(render(d))
    print("ok", sys.argv[2])
