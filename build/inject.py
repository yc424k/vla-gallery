"""template.html에 데이터·장치·번역을 넣어 페이지 본문을 만든다.
사용: inject.py <template> <data.json> <out> [lang]   (lang: ko(기본)·en·ja·zh, 번역은 i18n/<lang>.json)"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i18n_html import translate
tpl, data, out = sys.argv[1:4]
lang = sys.argv[4] if len(sys.argv) > 4 else "ko"
s = open(tpl, encoding="utf-8").read()
d = json.load(open(data, encoding="utf-8"))
dev_path = os.path.join(os.path.dirname(os.path.abspath(data)), "devices.json")
if "__DEVICES__" in s:
    dv = json.load(open(dev_path, encoding="utf-8"))
    assert s.count("__DEVICES__") == 1
    s = s.replace("__DEVICES__", json.dumps(dv, ensure_ascii=False).replace("</", "<\\/"))
tr = {}
if lang != "ko":
    root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "i18n")
    tr = json.load(open(os.path.join(root, lang + ".json"), encoding="utf-8"))
    s = translate(s, tr)
assert s.count("__LANG__") == 1 and s.count("__I18N__") == 1
s = s.replace("__LANG__", lang).replace("__I18N__", json.dumps(tr, ensure_ascii=False).replace("</", "<\\/"))
# 홈의 분류별 모델 목록 링크: 분류마다 모델 목록 페이지(m/)의 해당 구획(#g<분류 번호>)으로 보낸다.
# 모델별 링크 전체는 m/ 목록 페이지와 sitemap.xml에 있으므로 홈에는 두지 않는다
import html as H
groups = []
for m in sorted(d, key=lambda m: m["gi"]):
    if m["group"] not in [g for g, _, _ in groups]: groups.append((m["group"], m["gi"], []))
    groups[[g for g, _, _ in groups].index(m["group"])][2].append(m)
links = "\n".join('<a href="m/#g%d">%s<span>%d</span></a>' % (gi, H.escape(tr.get(g, g)), len(ms)) for g, gi, ms in groups)
assert s.count("__MODEL_LINKS__") == 1
s = s.replace("__MODEL_LINKS__", links)
js = json.dumps(d, ensure_ascii=False).replace("</", "<\\/")
assert s.count("__DATA__") == 1
s = s.replace("__DATA__", js)
open(out, "w", encoding="utf-8").write(s)
print(out, lang, len(s.encode("utf-8")), "bytes")
