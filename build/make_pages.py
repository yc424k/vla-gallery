"""모델별 정적 페이지와 사이트맵을 만든다(검색 노출용).
사용: make_pages.py <data.json> <i18n 폴더> <docs 폴더>
- 기본 언어(영어) docs/m/<id>/, 다른 언어 docs/<lang>/m/<id>/ (한국어는 원문, 나머지는 i18n/<lang>.json이 있을 때)
- 언어마다 모델 목록 docs[/<lang>]/m/index.html, 공용 스타일 docs/assets/model.css
- docs/sitemap.xml을 홈·모델 목록·모델 페이지 전체로 다시 쓴다
표 항목명과 데이터 값은 갤러리와 같은 번역 사전(i18n/<lang>.json)으로 바꾸고, 이 페이지에만 쓰는 문구는 아래 PL에 있다."""
import datetime, html as H, json, os, re, shutil, sys

data_path, i18n_dir, docs = sys.argv[1:4]
SITE = "https://vla-gallery.is-a.dev/"
DEFAULT = "en"  # 사이트 맨 위(/)에 놓는 언어. make_site.py의 DEFAULT와 같게 둔다
LANGS = [l for l in ("en", "ko", "ja", "zh") if l == "ko" or os.path.exists(os.path.join(i18n_dir, l + ".json"))]
LANGNAME = {"ko": "한국어", "en": "English", "ja": "日本語", "zh": "简体中文"}
HREFLANG = {"ko": "ko", "en": "en", "ja": "ja", "zh": "zh-Hans"}
LOCALE = {"ko": "ko_KR", "en": "en_US", "ja": "ja_JP", "zh": "zh_CN"}
today = datetime.date.today().isoformat()
D = json.load(open(data_path, encoding="utf-8"))
TPL = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gallery", "template.html"), encoding="utf-8").read()

# 이 페이지에만 쓰는 문구 (ko, en, ja, zh)
PL = {
    "suffix": ("구조·백본 LLM·학습·추론 메모리", "Architecture, Backbone LLM, Training & Inference Memory",
               "構造・バックボーンLLM・学習・推論メモリ", "架构、骨干LLM、训练与推理内存"),
    "home": ("로봇 VLA 갤러리", "Robot VLA Gallery", "ロボット VLA ギャラリー", "机器人 VLA 图库"),
    "list": ("모델 목록", "All models", "モデル一覧", "模型列表"),
    "view": ("갤러리에서 보기", "Open in the gallery", "ギャラリーで開く", "在图库中打开"),
    "same": ("같은 분류의 모델", "Other models in this category", "同じ分類のモデル", "同类其他模型"),
    "prev": ("이전 모델", "Previous", "前のモデル", "上一个"),
    "next": ("다음 모델", "Next", "次のモデル", "下一个"),
    "s_over": ("개요", "Overview", "概要", "概述"),
    "s_arch": ("구조", "Architecture", "構造", "架构"),
    "s_train": ("학습", "Training", "学習", "训练"),
    "s_inf": ("추론", "Inference", "推論", "推理"),
    "s_rl": ("강화학습 · 베이스", "Reinforcement learning & base", "強化学習・ベース", "强化学习与底盘"),
    "s_note": ("비고", "Notes", "備考", "备注"),
    "list_title": ("로봇 VLA(Vision-Language-Action)·VA 모델 {0}개 목록", "{0} Robot Vision-Language-Action (VLA) Models", "ロボット VLA（Vision-Language-Action）・VA モデル {0} 件一覧", "{0} 个机器人 VLA（Vision-Language-Action）/VA 模型列表"),
    "list_desc": ("2022~2026 로봇 VA·VLA 모델 {0}개의 개별 사양 페이지. 백본 LLM, 액션 헤드, 학습 GPU·데이터, 추론 장치·메모리, 강화학습, 베이스 제어를 모델마다 정리했다.",
                  "Spec pages for {0} robot VA/VLA models (2022–2026): backbone LLM, action head, training GPUs and data, inference device and memory, RL usage and base control.",
                  "2022〜2026年のロボット VA・VLA モデル {0} 件の個別仕様ページ。バックボーンLLM、アクションヘッド、学習GPU・データ、推論デバイス・メモリ、強化学習、ベース制御をまとめた。",
                  "2022–2026 年 {0} 个机器人 VA/VLA 模型的规格页面：骨干 LLM、动作头、训练 GPU 与数据、推理设备与内存、强化学习和底盘控制。"),
    "count": ("모델 {0}개", "{0} models", "{0} モデル", "{0} 个模型"),
}
LI = {l: i for i, l in enumerate(["ko", "en", "ja", "zh"])}

def font_link():
    m = re.search(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com[^"]*">', TPL)
    return m.group(0) if m else ""

def tokens():
    a = TPL.index(":root{")
    b = TPL.index("*{box-sizing:border-box}")
    return TPL[a:b]

CSS = tokens() + """*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.65 var(--font-body);font-variant-numeric:tabular-nums;-webkit-text-size-adjust:100%}
a{color:var(--accent)}
:focus-visible{outline:2px solid var(--focus);outline-offset:2px}
.mono{font-family:var(--font-data);font-variant-numeric:tabular-nums}
.wrap{max-width:980px;margin:0 auto;padding:0 16px}
/* 머리: 메인 갤러리 메뉴(.jump)와 같은 키 컬러 띠·검은 괘선·브랜드 마크 */
.top{background:var(--surface);border-top:3px solid var(--accent);border-bottom:1px solid var(--ink)}
.top .wrap{display:flex;flex-wrap:wrap;gap:0 18px;align-items:center;min-height:52px;font-size:13.5px}
.top a{color:var(--ink-2);text-decoration:none}.top a:hover{color:var(--ink)}
.top .brand{font-family:var(--font-display);font-weight:700;font-size:15px;letter-spacing:-.01em;color:var(--ink);display:inline-flex;align-items:center;gap:8px;white-space:nowrap}
.top .brand::before{content:"";flex:none;width:12px;height:12px;border:2px solid var(--ink);box-shadow:inset 0 0 0 2px var(--surface),inset 0 0 0 6px var(--accent)}
.top .brand:hover{color:var(--accent)}
.top .links{display:flex;gap:16px}
.top .tools{display:flex;align-items:center;gap:8px}
.top .langs{margin-left:auto;display:flex;gap:10px;margin-right:4px}.top .langs [aria-current]{color:var(--ink);font-weight:600;box-shadow:inset 0 -2px 0 var(--accent)}
.tb{flex:none;height:32px;min-width:32px;display:inline-flex;align-items:center;justify-content:center;gap:6px;padding:0 9px;border:1px solid var(--line);border-radius:var(--r-sm);background:var(--surface);color:var(--ink-2);font:inherit;font-size:13px;cursor:pointer;white-space:nowrap}
.top .tb:hover,.tb:hover{color:var(--ink);border-color:var(--accent)}
.tb svg{width:16px;height:16px}
.tb .moon{display:none}
:root[data-theme="dark"] .tb .sun{display:none} :root[data-theme="dark"] .tb .moon{display:block}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]) .tb .sun{display:none} :root:not([data-theme="light"]) .tb .moon{display:block}}
.crumb{font-size:13px;color:var(--ink-3);margin:22px 0 0}.crumb a{color:var(--ink-3)}
h1{font-family:var(--font-display);font-size:clamp(26px,5vw,38px);line-height:1.2;letter-spacing:-.01em;margin:8px 0 4px;overflow-wrap:anywhere}
.full{color:var(--ink-2);margin:0 0 4px;font-size:14px}
.by{color:var(--ink-2);margin:0;font-size:14px}
.tags{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 0;padding:0;list-style:none}
.tags li{font-size:12px;color:var(--ink-2);border:1px solid var(--line);border-radius:var(--r-sm);padding:1px 7px;background:var(--surface)}
/* 2단 머리: 왼쪽 이름·사양 셀·요약, 오른쪽 정적 구조도 */
.hd{display:grid;grid-template-columns:minmax(0,1fr) 316px;gap:8px 32px;align-items:start}
.hd-l{min-width:0}
/* 데이터시트 사양 셀 */
.spec{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin:16px 0 0;border-top:2px solid var(--ink);border-left:1px solid var(--line);background:var(--surface)}
.spec>div{padding:7px 10px 9px;border-right:1px solid var(--line);border-bottom:1px solid var(--line);min-width:0}
.spec dt{font-family:var(--font-data);font-size:10.5px;letter-spacing:.04em;text-transform:uppercase;color:var(--ink-3);line-height:1.3}
:lang(ko) .spec dt,:lang(ja) .spec dt,:lang(zh) .spec dt{font-family:var(--font-body);font-size:11px;letter-spacing:0}
.spec dd{margin:3px 0 0;font-family:var(--font-data);font-size:16px;font-weight:500;line-height:1.3;overflow-wrap:anywhere}
.spec dd small{display:block;font-family:var(--font-body);font-size:11.5px;font-weight:400;color:var(--ink-2);margin-top:2px}
.spec .nil{color:var(--ink-3);font-weight:400}
.spec dd .w{font-family:var(--font-body);font-size:14px;font-weight:600}
.od{display:inline-flex;align-items:center;gap:7px;font-family:var(--font-body);font-size:14px;font-weight:600}
.od::before{content:"";flex:none;width:8px;height:8px;border-radius:50%;background:var(--ink-3)}
.od.ok{color:var(--good)} .od.ok::before{background:var(--good)}
.od.part{color:var(--good)} .od.part::before{background:linear-gradient(90deg,var(--good) 50%,transparent 50%);box-shadow:inset 0 0 0 1.5px var(--good)}
.od.no,.od.na{color:var(--ink-3);font-weight:400}
.od.na::before{background:transparent;box-shadow:inset 0 0 0 1.5px var(--ink-3)}
.sum{font-size:16.5px;margin:18px 0;word-break:keep-all;overflow-wrap:anywhere}
.acts{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 8px}
.acts a{display:inline-block;border:1px solid var(--ink);border-radius:var(--r-sm);padding:7px 13px;font-size:13.5px;text-decoration:none;color:var(--ink);background:transparent}
.acts a:hover{background:var(--sunk)}
.acts a.pri{background:var(--ink);color:var(--bg)}.acts a.pri:hover{background:var(--ink-2);border-color:var(--ink-2)}
/* 구조도: 갤러리와 같은 모눈 바탕과 블록 색 토큰. 테마를 바꾸면 CSS 변수로 함께 바뀐다 */
.fig{margin:22px 0 0;background-color:var(--sunk);background-image:linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);background-size:12px 12px;border:1px solid var(--line);border-top:2px solid var(--ink);padding:6px 6px 2px}
.fig svg{display:block;width:100%;height:auto;max-width:360px;margin:0 auto}
.fig figcaption{font-family:var(--font-data);font-size:10.5px;letter-spacing:.04em;text-transform:uppercase;color:var(--ink-3);padding:2px 4px 6px}
:lang(ko) .fig figcaption,:lang(ja) .fig figcaption,:lang(zh) .fig figcaption{font-family:var(--font-body);font-size:11px;letter-spacing:0}
svg text{font-family:var(--font-body)}
.k-in{--kc:var(--k-in)} .k-vis{--kc:var(--k-vis)} .k-txt{--kc:var(--k-txt)} .k-llm{--kc:var(--k-llm)} .k-pol{--kc:var(--k-pol)}
.k-head{--kc:var(--k-head)} .k-world{--kc:var(--k-world)} .k-ctrl{--kc:var(--k-ctrl)} .k-out{--kc:var(--k-out)}
.blk{fill:color-mix(in srgb,var(--kc) 11%,var(--surface));stroke:var(--kc);stroke-width:1.25}
.blk-in{fill:var(--surface);stroke-dasharray:4 3}
.blk-out{fill:var(--surface);stroke-width:1.6}
.bk{fill:var(--kc);font-size:9.5px;font-weight:600;letter-spacing:.04em}
.bl{fill:var(--ink);font-size:12.5px;font-weight:600}
.bs{fill:var(--ink-2);font-size:11px}
.arr{stroke:var(--ink-3);stroke-width:1.25;fill:none}
.arrh{fill:var(--ink-3)}
h2{font-family:var(--font-display);font-size:19px;margin:30px 0 6px;padding-bottom:6px;border-bottom:2px solid var(--ink)}
dl.rows{display:grid;grid-template-columns:minmax(0,190px) minmax(0,1fr);margin:0}
.rows dt,.rows dd{padding:8px 0;border-bottom:1px solid var(--line);margin:0;overflow-wrap:anywhere}
.rows dt{color:var(--ink-2);font-size:13.5px;padding-right:14px}
.rows dd{font-size:14.5px}
.paper{font-size:15px}.paper small{font-family:var(--font-data);color:var(--ink-3);margin-left:6px}
.rel ul{list-style:none;padding:0;margin:0;columns:2 220px;column-gap:24px}
.rel li{padding:5px 0;border-bottom:1px solid var(--line);break-inside:avoid;font-size:14px}
.rel li small{color:var(--ink-3);font-family:var(--font-data);margin-left:6px}
.pn{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:34px 0 0}
.pn a{border-top:2px solid var(--ink);padding:8px 0;text-decoration:none;color:var(--ink)}
.pn a:hover{border-top-color:var(--accent)}
.pn small{display:block;color:var(--ink-3);font-size:12px}.pn .nx{text-align:right;grid-column:2}
.grp h2 small{font-family:var(--font-data);font-weight:400;color:var(--ink-3);font-size:12.5px;margin-left:8px}
.grp table{width:100%;border-collapse:collapse;font-size:14px}
.grp td{padding:7px 8px 7px 0;border-bottom:1px solid var(--line);vertical-align:top}
.grp td:first-child{width:32%;font-weight:600}.grp td.d{font-family:var(--font-data);font-size:12.5px;color:var(--ink-3);white-space:nowrap;width:70px}
footer{margin:48px 0 0;padding:20px 0 48px;border-top:1px solid var(--line);font-size:13px;color:var(--ink-3)}
@media (max-width:820px){.hd{grid-template-columns:minmax(0,1fr)}.hd .fig{margin-top:4px}}
@media (max-width:600px){
  .top .wrap{padding-block:6px;gap:6px 14px}
  .top .tools{order:2;margin-left:auto}.top .links{order:3;flex-basis:100%;gap:14px;overflow-x:auto;white-space:nowrap}
  .top .langs{order:4;flex-basis:100%;margin:0;overflow-x:auto;white-space:nowrap}
  .tb .t{display:none}
  .spec{grid-template-columns:repeat(2,minmax(0,1fr))}
  dl.rows{grid-template-columns:1fr}.rows dt{border-bottom:0;padding-bottom:0}.grp td.d{display:none}.grp td:first-child{width:45%}}
"""

# 테마 버튼: 메인 갤러리와 같은 localStorage 'vla-theme' 값을 읽고 쓴다
THEME_JS = ('<script>(function(){var r=document.documentElement,b=document.getElementById("theme-btn");if(!b)return;'
            'b.addEventListener("click",function(){var t=r.getAttribute("data-theme"),d=t?t==="dark":matchMedia("(prefers-color-scheme: dark)").matches,'
            'n=d?"light":"dark";r.setAttribute("data-theme",n);try{localStorage.setItem("vla-theme",n);}catch(e){}});})();</script>')
GH = "https://github.com/yc424k/vla-gallery"
SUN = ('<svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/>'
       '<path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'
       '<svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>')
GH_ICON = ('<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>')

HEAD_JS = ('<script>(function(){try{var t=localStorage.getItem("vla-theme");'
           'if(t==="light"||t==="dark")document.documentElement.setAttribute("data-theme",t);}catch(e){}})();</script>')

def e(s):
    return H.escape("" if s is None else str(s), quote=True)

def short(name):
    m = re.match(r"^(.*?) \((.+?)\)(.*)$", name)
    return ((m.group(1) + m.group(3)).strip(), name) if m and len(m.group(2)) > 13 else (name, None)

def base_of(l):
    return "/" if l == DEFAULT else "/" + l + "/"

def page_url(l, mid=None):
    return SITE.rstrip("/") + base_of(l) + "m/" + (mid + "/" if mid else "")

def fmt(v, nd=1):
    if v is None: return None
    if isinstance(v, (int, float)):
        return "{:,.0f}".format(v) if nd == 0 else ("{:,.%df}" % nd).format(v).rstrip("0").rstrip(".")
    return str(v)

def clip(s, n=158):
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[:n - 1].rstrip() + "…"

# ---------- 정적 구조도 (template.html의 pipeline()·diagram()을 옮긴 것) ----------
# 브라우저의 canvas measureText 대신 글자 폭 표를 쓴다. IBM Plex Sans KR(600 12.5px·400 11px)과
# 대체 글꼴(sans-serif)에서 잰 값 중 큰 쪽(em 단위 ×1000)이라, 어느 글꼴로 그려져도 블록 밖으로 넘치지 않는다.
_ASC = "".join(chr(i) for i in range(32, 127))
_AW = [278,333,474,713,600,960,722,260,337,337,556,600,299,402,299,437,600,600,600,600,600,600,600,600,600,600,333,333,600,600,600,611,975,
       722,722,722,722,667,611,778,722,423,556,722,611,833,722,778,667,778,722,667,611,722,667,949,667,667,611,333,437,333,600,565,600,
       559,611,556,611,558,350,611,611,278,278,562,294,889,611,611,611,611,393,556,374,611,556,819,556,556,502,389,376,389,600]
CW = dict(zip(_ASC, _AW))
CW.update({"·": 350, "…": 1000, "–": 600, "—": 1000, "×": 600, "≈": 600, "±": 600, "°": 470, "→": 1000, "π": 770, "τ": 450, "μ": 620})

def text_w(t, px):
    return sum(CW.get(ch, 1030 if ord(ch) >= 0x2E80 else 800) for ch in t) * px / 1000

def wrap(text, px, mx):
    mx -= 2  # 반올림·힌팅 여유
    lines, cur = [], ""
    def split_word(w):
        if text_w(w, px) <= mx: return [w]
        out, t = [], ""
        for ch in w:
            if text_w(t + ch, px) > mx: out.append(t); t = ch
            else: t += ch
        if t: out.append(t)
        return out
    for w in str(text).split():
        t = cur + " " + w if cur else w
        if text_w(t, px) <= mx: cur = t
        else:
            if cur: lines.append(cur)
            parts = split_word(w); cur = parts.pop(); lines.extend(parts)
    if cur: lines.append(cur)
    return lines or [""]

KIND_KO = {"in": "입력", "vis": "비전 인코더", "txt": "텍스트·토큰 인코더", "llm": "백본 LLM·VLM", "pol": "정책 트랜스포머",
           "head": "액션 헤드", "world": "영상 WORLD MODEL", "ctrl": "저수준 제어기", "out": "출력"}

def is_na(v):
    return v is None or v == "" or bool(re.match(r"^(미공개|미기재|미확인|해당 없음)", str(v)))

def pipeline(m, tx):
    if m.get("pipe"): return [{"k": b[0], "t": b[1], "s": b[2] if len(b) > 2 else ""} for b in m["pipe"]]
    b = []
    inp = m.get("inp") or ("고유감각 · 목표 모션" if m.get("hk") == "RL 정책" else "이미지 · 로봇 상태" if m["type"] == "VA" else "이미지 · 언어 · 로봇 상태")
    b.append({"k": "in", "t": inp})
    if m.get("vis") and not is_na(m["vis"]) and not m["vis"].startswith("없음"): b.append({"k": "vis", "t": m["vis"]})
    if m.get("txt"): b.append({"k": "txt", "t": m["txt"]})
    if m.get("world"): b.append({"k": "world", "t": m["world"]})
    if m.get("fam") != "없음":
        llm = m.get("llm")
        if not llm or llm in ("미공개", "미확인"): b.append({"k": "llm", "t": "백본 미공개"})
        else:
            ps = llm.split(" · ")
            b.append({"k": "llm", "t": ps[0], "s": " · ".join(ps[1:])})
    if m.get("trunk") and not is_na(m["trunk"]): b.append({"k": "pol", "t": m["trunk"]})
    if m.get("head"):
        b.append({"k": "ctrl" if m.get("hk") == "RL 정책" else "head", "t": m["head"], "s": "" if m.get("hk") in ("RL 정책", "미공개") else m.get("hk")})
    o = []
    if (m.get("chunk") or "").startswith("없음"): o.append(tx("단일 스텝 행동"))
    elif not is_na(m.get("chunk")): o.append(tx("청크 {0}").replace("{0}", tx(m["chunk"])))
    if not is_na(m.get("hz")): o.append(tx(m["hz"]))
    b.append({"k": "out", "t": " · ".join(o) if o else "로봇 액션"})
    return b

def diagram(m, tx, label, W=300):
    bx, bw = 8, W - 16
    inner = bw - 20
    y, parts = 6, []
    blocks = pipeline(m, tx)
    for i, b in enumerate(blocks):
        lab = wrap(tx(b["t"]), 12.5, inner)
        sub = wrap(tx(b["s"]), 11, inner) if b.get("s") else []
        show_k = b["k"] not in ("in", "out")
        h = 9 + (12 if show_k else 0) + len(lab) * 16 + len(sub) * 14 + 6
        cls = "blk" + (" blk-in" if b["k"] == "in" else "") + (" blk-out" if b["k"] == "out" else "")
        parts.append('<g class="k-%s"><rect class="%s" x="%d" y="%d" width="%d" height="%d" rx="2"/>' % (b["k"], cls, bx, y, bw, h))
        ty = y + 4
        if show_k:
            ty += 12; parts.append('<text class="bk" x="%d" y="%d">%s</text>' % (bx + 10, ty, e(tx(KIND_KO[b["k"]]))))
        for line in lab:
            ty += 16; parts.append('<text class="bl" x="%d" y="%d">%s</text>' % (bx + 10, ty - 2, e(line)))
        for line in sub:
            ty += 14; parts.append('<text class="bs" x="%d" y="%d">%s</text>' % (bx + 10, ty - 2, e(line)))
        parts.append("</g>")
        y += h
        if i < len(blocks) - 1:
            cx = W // 2
            parts.append('<path class="arr" d="M%d %dV%d"/><path class="arrh" d="M%d %dL%d %dL%d %dZ"/>' % (cx, y + 1, y + 9, cx - 4, y + 8, cx + 4, y + 8, cx, y + 13))
            y += 14
    return '<svg viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="%s">%s</svg>' % (W, y + 6, W, y + 6, e(label), "".join(parts))

def build(l):
    tr = {} if l == "ko" else json.load(open(os.path.join(i18n_dir, l + ".json"), encoding="utf-8"))
    tx = lambda s: s if s is None or s not in tr else tr[s]
    def P(k, *a):
        t = PL[k][LI[l]]
        for i, x in enumerate(a): t = t.replace("{%d}" % i, str(x))
        return t
    NA = tx("미공개")

    def rows(m):
        p = m["paper"]
        base = m["base"]; ts = [t for t in base["types"] if t != "고정"]
        base_t = ("·".join(tx(t) for t in ts) + (" (" + tx(base["cat"]) + ")" if base.get("cat") else "") if ts else tx("고정")) + " · " + tx(base["how"])
        uses = m["rl"] in ("사용", "일부")
        rl_t = tx(m["rl"]) + (" (" + tx(m["rlcat"]) + ")" if uses else "") + " · " + tx(m["rlwhere"])
        gpuh = fmt(m["gpuh"], 0) + " (" + tx(m.get("gpuh_basis") or "") + ")" if m.get("gpuh") is not None else NA
        def tg(t):
            def rng(v, f): return "–".join(f(x) for x in (v if isinstance(v, list) else [v]))
            n = tx(t["nt"]) if t.get("nt") else NA if t["n"] is None else tx("1장") if t["n"] == 1 else tx("{0}장").replace("{0}", rng(t["n"], lambda x: fmt(x, 0)))
            hi = t["h"][1] if isinstance(t["h"], list) else t["h"]
            h = tx(t["ht"]) if t.get("ht") else NA if hi is None else (tx("{0}일") if hi >= 48 else tx("{0}시간")).replace("{0}", rng(t["h"], lambda x: fmt(x / 24 if hi >= 48 else x)))
            return tx(t["st"]) + (" (" + tx(t["p"]) + ")" if t.get("p") else "") + ": " + tx(t["acc"]) + " · " + n + " · " + h + (" · " + tx(t["s"]) if t.get("s") else "")
        tgs = " / ".join(tg(t) for t in m.get("tg") or []) or NA
        return [
            ("s_over", [("분류", tx(m["group"])), ("유형", m["type"]), ("발표", m["date"]), ("기관", tx(m["org"])),
                        ("가중치 공개", tx(m["open"])), ("파라미터", tx(m["params"]))]),
            ("s_arch", [("백본 LLM", tx(m["llm"])), ("비전 인코더", tx(m["vis"]) or "—"),
                        ("액션 헤드", tx(m["head"]) + (" (" + tx(m["hk"]) + ")" if m.get("hk") else "")),
                        ("청크", tx(m["chunk"])), ("제어 주기", tx(m["hz"])), ("구조 원문 요약", tx(m["backbone_text"]))]),
            ("s_train", [("사전학습 가속기", tx(m["pre_hw"])), ("사전학습 기간", tx(m["pre_time"])), ("사전학습 스텝·배치", tx(m["pre_steps"])),
                         ("GPU·TPU-시간", gpuh), ("학습 GPU 종류·장수·기간", tgs), ("파인튜닝", tx(m["ft"])), ("데이터 종류", tx(m["dtype"])), ("데이터 규모", tx(m["dscale"])),
                         ("주요 데이터셋", tx(m["datasets"])), ("태스크·평가", tx(m["tasks"])), ("로봇", tx(m["robots"]))]),
            ("s_inf", [("추론 장치·속도", tx(m["infer"]) or NA), ("추론 메모리", tx(m["mem"]) or NA),
                       ("가중치 bf16 (계산)", fmt(m["w16"]) + " GB" if m.get("w16") is not None else NA), ("실행 위치", tx(m["dep"]) or NA)]),
            ("s_rl", [("강화학습", rl_t), ("강화학습 근거", m.get("rlsrc")), ("베이스 제어", base_t)]),
            ("s_note", [("핵심 특징", tx(m["feature"])), ("비고", tx(m["note"])), ("검증", tx(m["verify"]))]),
        ]

    NIL = '<span class="nil">—</span>'
    def spec(m):
        """데이터시트 머리 셀: 파라미터·액션 헤드·제어 주기·가중치 공개"""
        pb = m.get("pb")
        size = NIL if pb is None else '<span title="%s">%s</span>' % (e(tx(m["params"])), (fmt(pb, 0 if pb >= 10 else 1) + "B") if pb >= 1 else fmt(pb * 1000, 0) + "M")
        hk = m.get("hk")
        head_v = NIL if is_na(hk) else '<span class="w">%s</span>' % e(tx(hk))
        hz = m.get("hz")
        r = None if is_na(hz) else re.search(r"(\d+(?:\.\d+)?(?:\s*[–-]\s*\d+(?:\.\d+)?)?)\s*Hz", hz)
        if r:
            v = re.sub(r"\s+", "", r.group(1)) + " Hz"
            hz_v = v + ("" if hz.strip() == v else "<small>%s</small>" % e(tx(hz)))
        else:
            hz_v = NIL if is_na(hz) else '<span class="w">%s</span>' % e(tx(hz))
        o = m.get("open")
        od = ('<span class="od ok">%s</span>' % e(tx("가중치 공개")) if o == "예" else '<span class="od part">%s</span>' % e(tx("가중치 일부 공개")) if o == "일부"
              else '<span class="od no">%s</span>' % e(tx("비공개")) if o == "아니오" else '<span class="od na">%s</span>' % e(tx("공개 여부 미확인")))
        cell = lambda k, v: "<div><dt>%s</dt><dd>%s</dd></div>" % (e(tx(k)), v)
        return '<dl class="spec">%s%s%s%s</dl>\n' % (cell("파라미터", size), cell("액션 헤드", head_v), cell("제어 주기", hz_v), cell("가중치 공개", od))

    def dd(v):
        v = str(v)
        return '<a href="%s" rel="noopener">%s</a>' % (e(v), e(v)) if re.match(r"^https?://\S+$", v) else e(v)

    def head(title, desc, url, alt_urls, ld, kind="article"):
        alts = "".join('<link rel="alternate" hreflang="%s" href="%s">\n' % (HREFLANG[x], alt_urls[x]) for x in LANGS)
        alts += '<link rel="alternate" hreflang="x-default" href="%s">\n' % alt_urls[DEFAULT]
        return ('<!doctype html>\n<html lang="%s">\n<head>\n<meta charset="utf-8">\n'
                '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
                "<title>%s</title>\n<meta name=\"description\" content=\"%s\">\n"
                '<link rel="canonical" href="%s">\n%s'
                '<meta property="og:type" content="%s"><meta property="og:site_name" content="Robot VLA Gallery">\n'
                '<meta property="og:title" content="%s"><meta property="og:description" content="%s">\n'
                '<meta property="og:url" content="%s"><meta property="og:locale" content="%s">\n'
                '<meta property="og:image" content="%sassets/og-%s.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">\n'
                '<meta name="twitter:card" content="summary_large_image">\n'
                '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
                "%s\n<link rel=\"stylesheet\" href=\"/assets/model.css\">\n%s\n"
                '<script type="application/ld+json">%s</script>\n</head>\n<body>\n') % (
            l, e(title), e(desc), url, alts, kind, e(title), e(desc), url, LOCALE[l], SITE, l, font_link(), HEAD_JS,
            json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"))

    def top(alt_urls):
        langs = "".join('<a href="%s" hreflang="%s"%s>%s</a>' % (alt_urls[x], HREFLANG[x], ' aria-current="true"' if x == l else "", LANGNAME[x]) for x in LANGS)
        return ('<header class="top"><div class="wrap"><a class="brand" href="%s">%s</a>'
                '<nav class="links"><a href="%sm/">%s</a><a href="%s#gallery">%s</a></nav>'
                '<nav class="langs" aria-label="Language">%s</nav>'
                '<div class="tools"><a class="tb" href="%s" rel="noopener" aria-label="GitHub">%s<span class="t">GitHub</span></a>'
                '<button type="button" class="tb" id="theme-btn" aria-label="%s" title="%s">%s</button></div></div></header>\n') % (
            base_of(l), e(P("home")), base_of(l), e(P("list")), base_of(l), e(tx("갤러리")), langs,
            GH, GH_ICON, e(tx("밝은·어두운 테마 바꾸기")), e(tx("테마 바꾸기")), SUN)

    foot = ('<footer><div class="wrap">Robot VLA Gallery · <a href="%s">%s</a> · %s</div></footer>\n' + THEME_JS + '\n</body>\n</html>\n') % (
        base_of(l), SITE.replace("https://", "").rstrip("/"), today)

    out_root = os.path.join(docs, "m") if l == DEFAULT else os.path.join(docs, l, "m")
    if os.path.isdir(out_root): shutil.rmtree(out_root)
    groups = []
    for m in D:
        if m["group"] not in groups: groups.append(m["group"])

    for i, m in enumerate(D):
        nm, full = short(m["name"])
        summ = tx(m.get("summary") or m.get("feature") or "")
        title = "%s — %s | Robot VLA Gallery" % (nm, P("suffix"))
        desc = clip("%s (%s, %s) — %s" % (nm, m["org"].split(";")[0].split("·")[0].strip(), m["date"], summ))
        url = page_url(l, m["id"])
        alt_urls = {x: page_url(x, m["id"]) for x in LANGS}
        p = m["paper"]
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "TechArticle", "headline": "%s — %s" % (nm, P("suffix")), "description": desc, "inLanguage": l,
             "url": url, "dateModified": today, "isPartOf": {"@type": "WebSite", "name": "Robot VLA Gallery", "url": SITE},
             "about": {"@type": "SoftwareSourceCode" if m["open"] == "예" else "CreativeWork", "name": m["name"],
                       "creator": {"@type": "Organization", "name": m["org"]}},
             **({"citation": {"@type": "ScholarlyArticle", "name": p["t"], "url": p["u"]}} if p.get("u") else {})},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": P("home"), "item": SITE.rstrip("/") + base_of(l)},
                {"@type": "ListItem", "position": 2, "name": P("list"), "item": page_url(l)},
                {"@type": "ListItem", "position": 3, "name": nm, "item": url}]}]}
        h = [head(title, desc, url, alt_urls, ld), top(alt_urls), '<main class="wrap">\n']
        h.append('<p class="crumb"><a href="%s">%s</a> / <a href="%sm/">%s</a> / %s</p>\n' % (
            base_of(l), e(P("home")), base_of(l), e(P("list")), e(tx(m["group"]))))
        h.append('<div class="hd"><div class="hd-l">\n<h1>%s</h1>\n' % e(nm))
        if full: h.append('<p class="full">%s</p>\n' % e(tx(full)))
        h.append('<p class="by">%s · <span class="mono">%s</span></p>\n' % (e(tx(m["org"])), e(m["date"])))
        h.append('<ul class="tags"><li>%s</li><li>%s</li></ul>\n' % (e(m["type"]), e(tx(m["group"]))))
        h.append(spec(m))
        h.append('<p class="sum">%s</p>\n' % e(summ))
        acts = ['<a class="pri" href="%s#m-%s">%s</a>' % (base_of(l), m["id"], e(P("view")))]
        if p.get("u"): acts.append('<a href="%s" rel="noopener">%s ↗</a>' % (e(p["u"]), e(tx(p["k"]))))
        src = m.get("src")
        if src and src != p.get("u") and "arxiv.org" not in src:
            lab = "GitHub" if "github" in src else "Hugging Face" if "huggingface.co" in src else tx("모델 카드 PDF") if src.lower().endswith(".pdf") else tx("공식 페이지")
            if src not in m["hf"] and not any(src == g or src.startswith(g + "/") for g in m["gh"]): acts.append('<a href="%s" rel="noopener">%s ↗</a>' % (e(src), e(lab)))
        if m["gh"]: acts.append('<a href="%s" rel="noopener">GitHub ↗</a>' % e(m["gh"][0]))
        if m["hf"]: acts.append('<a href="%s" rel="noopener">Hugging Face ↗</a>' % e(m["hf"][0]))
        h.append('<div class="acts">%s</div>\n</div>\n' % "".join(acts))
        lab = tx("{0} 구조도").replace("{0}", nm)
        h.append('<figure class="fig"><figcaption>%s</figcaption>%s</figure>\n</div>\n' % (e(tx("구조도")), diagram(m, tx, lab)))
        h.append("<h2>%s</h2>\n<p class=\"paper\">" % e(tx("논문")))
        if p.get("u"):
            h.append('<a href="%s" rel="noopener">%s</a><small>%s</small>' % (e(p["u"]), e(p["t"]), e("arXiv " + p["id"] if p.get("id") else tx(p["k"]))))
        else:
            h.append(e(tx("논문 없음")))
            if m.get("prel"):
                r = m["prel"]
                h.append(" · %s<a href=\"%s\" rel=\"noopener\">%s</a>" % (e(tx("관련 ")), e(r["u"]), e(r["t"])))
        h.append("</p>\n")
        if m["gh"]:
            h.append('<h2>GitHub</h2>\n<p class="paper">%s</p>\n' % "<br>".join(
                '<a href="%s" rel="noopener">%s</a>' % (e(u), e(u[19:])) for u in m["gh"]))
        if m["hf"]:
            h.append('<h2>Hugging Face</h2>\n<p class="paper">%s</p>\n' % "<br>".join(
                '<a href="%s" rel="noopener">%s</a>' % (e(u), e(u.split("huggingface.co/")[1])) for u in m["hf"]))
        for sk, rs in rows(m):
            rs = [(k, v) for k, v in rs if v not in (None, "")]
            if not rs: continue
            h.append('<h2>%s</h2>\n<dl class="rows">%s</dl>\n' % (e(P(sk)), "".join("<dt>%s</dt><dd>%s</dd>" % (e(tx(k)), dd(v)) for k, v in rs)))
        same = [x for x in D if x["group"] == m["group"] and x["id"] != m["id"]]
        if same:
            h.append('<section class="rel"><h2>%s</h2><ul>%s</ul></section>\n' % (e(P("same")), "".join(
                '<li><a href="%sm/%s/">%s</a><small>%s</small></li>' % (base_of(l), x["id"], e(short(x["name"])[0]), e(x["date"])) for x in same)))
        pn = '<nav class="pn">'
        if i > 0: pn += '<a href="%sm/%s/"><small>← %s</small>%s</a>' % (base_of(l), D[i - 1]["id"], e(P("prev")), e(short(D[i - 1]["name"])[0]))
        if i < len(D) - 1: pn += '<a class="nx" href="%sm/%s/"><small>%s →</small>%s</a>' % (base_of(l), D[i + 1]["id"], e(P("next")), e(short(D[i + 1]["name"])[0]))
        h.append(pn + "</nav>\n</main>\n" + foot)
        d = os.path.join(out_root, m["id"]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write("".join(h))

    # 모델 목록
    title = P("list_title", len(D)) + " | Robot VLA Gallery"
    desc = P("list_desc", len(D))
    alt_urls = {x: page_url(x) for x in LANGS}
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": P("list_title", len(D)), "description": desc,
          "url": page_url(l), "inLanguage": l, "dateModified": today,
          "mainEntity": {"@type": "ItemList", "numberOfItems": len(D),
                         "itemListElement": [{"@type": "ListItem", "position": k + 1, "url": page_url(l, m["id"]), "name": short(m["name"])[0]} for k, m in enumerate(D)]}}
    h = [head(title, desc, page_url(l), alt_urls, ld, "website"), top(alt_urls), '<main class="wrap">\n']
    h.append('<p class="crumb"><a href="%s">%s</a> / %s</p>\n<h1>%s</h1>\n<p class="sum">%s</p>\n' % (
        base_of(l), e(P("home")), e(P("list")), e(P("list_title", len(D))), e(desc)))
    for g in groups:
        ms = [m for m in D if m["group"] == g]
        h.append('<section class="grp" id="g%d"><h2>%s<small>%s</small></h2><table>%s</table></section>\n' % (ms[0]["gi"], e(tx(g)), e(P("count", len(ms))), "".join(
            '<tr><td><a href="%sm/%s/">%s</a></td><td class="d">%s</td><td>%s</td></tr>' % (
                base_of(l), m["id"], e(short(m["name"])[0]), e(m["date"]), e(clip(tx(m.get("summary") or ""), 90))) for m in ms)))
    h.append("</main>\n" + foot)
    open(os.path.join(out_root, "index.html"), "w", encoding="utf-8").write("".join(h))
    return len(D)

os.makedirs(os.path.join(docs, "assets"), exist_ok=True)
open(os.path.join(docs, "assets", "model.css"), "w", encoding="utf-8").write(CSS)
for l in LANGS:
    print("model pages", l, build(l))

# 사이트맵: 언어별 홈 + 모델 목록 + 모델 페이지
def entry(urls):
    links = "".join('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>\n' % (HREFLANG[x], urls[x]) for x in LANGS)
    links += '    <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>\n' % urls[DEFAULT]
    return "".join("  <url><loc>%s</loc><lastmod>%s</lastmod>\n%s  </url>\n" % (urls[x], today, links) for x in LANGS)
sets = [{x: SITE.rstrip("/") + base_of(x) for x in LANGS}, {x: page_url(x) for x in LANGS}]
sets += [{x: page_url(x, m["id"]) for x in LANGS} for m in D]
open(os.path.join(docs, "sitemap.xml"), "w", encoding="utf-8").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    + "".join(entry(u) for u in sets) + "</urlset>\n")
print("sitemap", len(sets) * len(LANGS), "urls")
