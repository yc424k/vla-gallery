# 로봇 VA·VLA 모델 비교 갤러리 — 인수인계

## 한눈에
- 2022~2026년 로봇 VA·VLA 모델 243개를 비교하는 정적 웹 갤러리와 엑셀 비교표다. 범위는 매니퓰레이션, 휴머노이드 전신 제어, 모바일 매니퓰레이션, 내비게이션이다.
- 카드마다 구조도, 논문 링크, 백본 LLM, 액션 헤드, 학습 GPU·시간·데이터, 추론 장치·속도·메모리, 강화학습 사용처, 베이스 제어 방식이 있다.
- 현재 게시본: claude.ai 아티팩트 https://claude.ai/artifact/CdHZuSinnVa9n6rXrx5DMH (사용자만 볼 수 있는 비공개 상태). 다음 목표는 GitHub Pages 배포다.
- 기준일:
  - 기존 165개 모델 수치: 2026-10-06
  - 모바일 매니퓰레이션·내비게이션 46개, 베이스 제어 분류, '내 장치' 추정: 2026-10-14
  - 추가 4개(Xiaomi-Robotics-1, LingBot-VLA 2.0, τ0-VLA, Spark-0): 2026-10-19
  - 추가 6개(Gemini Robotics 2.5, GR00T 2, Liber-0, AIRoA-0, NEO-VLA, Leap-VLA): 2026-11-13
  - 추가 6개(Praxis-1, ScaleVLA, Rho, KUAVO-VLA-1.0, MiniCPM-RobotManip, RLDX-1): 2026-11-25
  - 추가 2개(WALL-OSS-1.0, NeuroVLA): 2026-11-30
  - 추가 4개(Green-VLA, WALL-B, GreenWAM, Open-HumanWAM): 2026-12-07
  - 추가 4개(XR-1, LDA-1B, OpenFlyV2, Ψ0.1): 2026-12-14
  - 추가 3개(Helix 2.5, GO-3 Preview, π1): 2026-12-21
  - 추가 3개(GE-Act 2.0, IronMind, CogACT2): 2026-12-28

## 작업 방식
- 사용자와는 한국어로 대화한다.
- 고친 뒤에는 `./build.sh`로 다시 만들고, 렌더 점검을 거친 다음 `docs/index.html`까지 함께 커밋한다.

## 폴더
| 경로 | 내용 |
|---|---|
| `gallery/template.html` | 페이지 원본(HTML·CSS·JS 한 파일). `__DATA__`, `__DEVICES__` 자리에 JSON이 들어간다 |
| `gallery/data.json` | 빌드 결과(모델 243개). 직접 고치지 말고 아래 원천 파일을 고친 뒤 빌드한다 |
| `parts/rows_w1~w6.jsonl` | 기존 165개 모델 행(한국어 키 28개) |
| `parts/rows_w7.jsonl` | 데이터셋 67개 |
| `parts/rows_w8.jsonl` | 모바일·내비 46개 + 2026-10-19 추가 4개 + 2026-11-13 추가 6개 + 2026-11-25 추가 6개 + 2026-11-30 추가 2개 + 2026-12-07 추가 4개 + 2026-12-14 추가 4개 + 2026-12-21 추가 3개 + 2026-12-28 추가 3개(총 78개). `build.sh`가 `gallery/new_models.json`에서 다시 뽑는다 |
| `gallery/fields.py` | 기존 165개의 구조도·백본 LLM·헤드·추론 필드(`F`, 행 번호 1~165) |
| `gallery/rl.py` | 기존 165개의 강화학습 (상태, 분류, 사용 위치, 근거 URL) |
| `gallery/papers.py` | 논문 제목(`T`), 예외(`OWN`), 관련 논문(`REL`) |
| `gallery/new_models.json` | 신규 78개 레코드(row·fields·rl·paper·base·evidence, 독립 검증 반영본). 신규 모델의 원천 파일이다 |
| `gallery/base_existing.json` | 기존 165개의 베이스 제어(types·how·cat) |
| `gallery/github.json` | 모델 id → 공식 GitHub 코드 저장소 주소 목록(171개 모델, 2026-12-28 갱신). 저자·개발사 저장소만 넣고 제3자 재구현·프로젝트 소개 페이지용 저장소는 뺀다. 카드의 'GitHub' 줄, 모델별 페이지, 엑셀 'GitHub' 열에 쓰인다 |
| `gallery/hf.json` | 모델 id → 공식 Hugging Face 저장소 주소 목록(107개 모델, 2026-12-28 갱신). 저자·개발사가 올린 가중치만 넣고 제3자 파인튜닝·재업로드·양자화본은 뺀다. 카드의 'HF' 줄, '가중치 공개' 필터의 'Hugging Face 공개', 모델별 페이지, 엑셀 'Hugging Face' 열에 쓰인다 |
| `gallery/train_gpu.json` | 모델 id → 학습 GPU 종류·장수·기간 목록(124개 모델, 179건, 2026-12-28 갱신). 단계(`st`: 사전학습·사후학습·과제별 학습·파인튜닝·시뮬 RL), 세부(`p`), 기종(`acc`), 장수(`n`), 시간(`h`, 범위는 [최소, 최대]), 원문 표현(`nt`·`ht`), 출처 표기(`s`). 기존 행의 사전학습·파인튜닝 칸에서 뽑았고 추정은 넣지 않는다. 02 학습 자원의 'GPU 종류·장수·기간으로 분류', 카드·비교·모델별 페이지의 '학습 GPU 종류·장수·기간', 엑셀 '학습 GPU' 시트에 쓰인다 |
| `gallery/devices.json` | '내 장치' 계산용 장치 24종 사양과 출처 |
| `parts/sources_w*.md` | 엑셀 '출처' 시트용 링크 |
| `build/` | `build_data.py`(병합), `inject.py`(페이지 생성), `make_site.py`(배포용 완전한 HTML), `make_pages.py`(모델별 정적 페이지·sitemap.xml), `make_og.py`(링크 미리보기 이미지), `make_xlsx2.py`(엑셀), `shot4.py`·`shot5.py`(Playwright 렌더 점검) |
| `docs/` | GitHub Pages에 올릴 파일(`index.html`(영어), `ko/`·`ja/`·`zh/`, `en/`(→ `/` 안내), 모델별 페이지 `m/`·`<lang>/m/`, `assets/model.css`, `assets/og-<lang>.png`(링크 미리보기), `robots.txt`, `sitemap.xml`, `.nojekyll`, `CNAME`). `build.sh`가 다시 만든다(`CNAME` 제외). 검색용 메타 태그·사이트 주소(`SITE`)·언어별 hreflang은 `make_site.py`에 있다 |
| `i18n/` | 번역 사전(`en`·`ja`·`zh.json`), 용어집, 번역 대상 목록. 아래 '다국어' 참고 |
| `reports/` | 로봇 VA VLA 모델 비교표.xlsx |
| `research/notes/` | 주제별 조사 노트. `verification_*.md`(검증 노트)가 다른 노트보다 우선한다 |
| `research/mobile/` | 모바일·내비 조사 명세(`SPEC.md`), 조사 원본(`new_models.json`), 검증 결과(`verify_v*.json`), 적용 스크립트(`apply.py`) |
| `research/devspec/calib.py` | '내 장치' 추정 상수 보정 스크립트 |
| `research/drafts/` | 초기 보고서 섹션 초안 |
| `.claude/settings.json` | 커밋·PR에 Claude 서명이 붙지 않게 하는 설정(아래 Git 규칙) |

- `research/`는 `.gitignore`에 들어 있어 저장소에 올리지 않는다(로컬 전용). 빌드에는 필요 없다.
- `research/mobile/apply.py`는 조사 원본에 검증 수정을 적용해 네 파일을 만든 기록이다. 만드는 파일은 `gallery/new_models.json`, `parts/rows_w8.jsonl`, `parts/sources_w8.md`, `gallery/base_existing.json`이다.
  - 지금 돌리면 현재 파일과 똑같이 재현된다.
  - 이 네 파일을 직접 고친 뒤에는 돌리지 않는다(덮어쓴다).

## 빌드
- 전체 빌드: `./build.sh`. python3와 openpyxl이 필요하다.
- 렌더 점검:
  1. `pip install playwright && playwright install chromium`
  2. 저장소 루트에서 `mkdir -p shots && python3 build/shot5.py "$PWD/shots"`
  3. 콘솔 오류가 없고, `scrollWidth`가 화면 폭(1280·400)과 같은지 확인한다.

## 페이지 구성 (template.html)
01 추론 자원 / 02 학습 자원 / 03 메모리 계산기 / 04 내 장치 / 05 내 장치로 학습 / 06 백본 LLM / 07 강화학습 / 08 모바일 베이스 / 09 두 모델 비교 / 10 갤러리

- 페이지 나누기: 한 HTML 안에서 주소의 해시(`#infer`, `#gallery` 등)마다 섹션 하나만 보여 준다. 해시가 없으면 홈(첫 화면 + 페이지 목차)이다.
  - `<head>`의 스크립트가 첫 화면 전에 `html[data-page]`를 정하고, CSS가 그 값에 맞는 섹션만 보이게 한다. JS의 `PAGES`와 `route()`가 이후 이동을 맡는다.
  - 다음·이전 페이지 이동은 각 페이지 맨 아래의 `.pager` 버튼만 쓴다. 바닥에서 더 내리면 넘어가던 기능(`.pull`)은 뺐다.
  - 위쪽 메뉴(`.jump`)는 상위 5개 항목이다: 갤러리, 비교, 내 장치 도구 ▾(내 장치·내 장치로 학습·메모리 계산기), 분석 리포트 ▾(추론 자원·학습 자원·백본 LLM·강화학습·모바일 베이스), 표기 기준. 드롭다운은 눌러서 열고 바깥 클릭·Esc·페이지 이동으로 닫힌다. 하위 페이지가 열려 있으면 상위 버튼에 `.cur`가 붙는다. 1000px 미만에서는 메뉴 버튼(`#nav-toggle`)으로 세로 목록을 연다. 항목을 더할 때는 1000px 이상에서 네 언어 모두 한 줄에 들어가는지 확인한다.
  - `#m-<모델 id>`는 갤러리 페이지로 가서 그 카드로 스크롤하고 오른쪽 상세 드로어(`#drawer`)를 연다. 표 보기에서는 드로어만 연다. 드로어를 닫으면(Esc·배경·닫기) 주소를 `#gallery`로 바꾼다(`history.replaceState`). 뒤로 가기도 페이지 단위로 동작한다.
  - 섹션 사이를 오가는 버튼(비교 A·B, 메모리 계산, 갤러리에서 보기)은 `go("페이지")`로 이동한다.

- 02 학습 자원: GPU·TPU-시간(`gpuh`) 로그 막대그래프, GPU 종류별 분류 그래프·표(GPU 종류·학습 단계·장수·기간 필터)와 모델 243개 전체 학습 자원 표(사전학습 가속기·기간·GPU-시간·스텝·데이터 규모·데이터 시간·파인튜닝). 분류·공개 정보 필터와 정렬이 있다.
- 홈 히어로: 왼쪽은 태그(모델 수) + 기준일 문구 + 제목 + 두 줄 설명 + 버튼 2개(갤러리, 내 GPU로 돌릴 모델 찾기). 오른쪽 `.qv`는 대표 모델 3종(`PV`: RT-2·π0·GR00T N1.7) 구조도 탭과 장치 바(`#pv-dev`)다. 장치 바는 bf16·5 Hz 이상 실행 가능 수(`fitOf`)와 LoRA·1장·보통 배치·3일 이내 학습 가능 수(`tuneOf`)를 세고, 누르면 그 장치로 #fit·#tune을 연다. 그 아래에 대표 구조 7선, 페이지 목록, 분류별 모델 목록 링크 11개(모델 목록 페이지의 `m/#g<분류 번호>` 구획으로 간다)가 온다. 모델 243개 링크 전체는 홈에 두지 않고 `m/` 목록 페이지와 `sitemap.xml`에 둔다.
- 04 내 장치: 장치·정밀도·기준 Hz를 고르면 사용 가능한 모델을 보여 준다.
- 05 내 장치로 학습(`#tune`): 장치·GPU 수·학습 방식(전체 / LoRA / QLoRA / 액션 헤드만)·GPU당 배치·시간 한도를 고르면 파인튜닝 가능 모델과 GPU당 메모리, 1만 스텝 × 배치 32 예상 시간을 보여 준다. 가중치 공개(`open`이 예·일부)인 모델만 '학습 가능'으로 센다. 추정 상수는 template.html의 `TUNE`이고, 방법은 아래 '내 장치로 학습 추정 방식'에 있다.
- 10 갤러리 필터: 기본은 검색, 분류 칩, 백본·헤드·가중치 공개·정렬, 보기 전환(카드/표). 유형·연도·크기·추론·강화학습·내 장치·베이스·논문은 `상세 필터` 접힘(`#f-adv`)에 있고, 적용 개수를 숫자로 보인다.
- 갤러리 카드: 짧은 구조도(`diagram(m, 300, true)` → `diagramC`, 블록당 한 줄), 이름·기관·연월, 가중치 공개 상태 점, 계측 4칸(파라미터·액션 헤드·추론 속도·내 장치), 두 줄 요약, 버튼 3개(상세 보기·비교 담기·논문). 나머지 사양은 `drawerHtml()`이 그리는 드로어에 있다. '비교 담기'는 두 개가 모이면 비교 페이지로 간다.
  - '미공개·미사용·고정' 같은 부정형 기본값은 테두리 뱃지 없이 흐린 글자(`.nil`, 카드 앞면은 `—`)로 둔다.
  - 추론 속도 칸은 '추론 장치·속도' 원문에서 첫 속도 값(Hz·ms·초)만 뽑고(`speedT`), 없으면 제어 주기를 쓴다.
- 섹션 리듬: #infer는 메모리 그래프가 맨 위, 설명 4항목은 그래프 아래 노트 줄(`.factors.notes`). #fit·#tune은 장치 폼과 결과가 맨 위이고, 방식 설명은 맨 아래 접힘 가이드(`details.guide`)에 있다. #train·#base도 설명 4항목을 차트·표 아래 노트 줄로 둔다.
- 디자인 방향: 로보틱스 하드웨어 데이터시트·제어 계측기. 명조체·크림 종이·번호 목차 같은 에디토리얼 느낌은 뺐다.
  - 글꼴: 제목·모델명·브랜드는 `--font-display`(Space Grotesk, 한글은 IBM Plex Sans KR Bold), 본문은 IBM Plex Sans KR, 숫자·단위·코드는 `--font-data`(IBM Plex Mono). `body`에 `tabular-nums`를 걸어 숫자 폭을 고정한다. Space Grotesk에는 한글·가나·한자가 없으므로 한국어·일본어·중국어 화면은 `:root:lang()` 규칙으로 `--font-display`를 본문 서체로 바꿔 제목 안 라틴 글자까지 한 서체로 맞춘다(영어 화면만 Space Grotesk). 서체 링크는 `make_pages.py`가 그대로 가져가므로 Google Fonts 링크 한 줄로 유지한다.
  - 색: 바탕은 차가운 랩 톤(라이트 `--bg #F4F5F2`·`--surface #FFF`·`--ink #111315`, 다크 `--bg #0C0E10`·`--surface #14171A`). 키 컬러는 청사진 블루 하나(`--accent` 라이트 `#1438A6`, 다크 `#7C98F2`, 위 글자색 `--on-accent`)이고 메뉴 위 띠·활성 메뉴 밑줄·포커스·hover 테두리·핵심 버튼(`.btn.primary`)·진행 막대·계산 결과 숫자(`.big`, `.fitsum .k`)에만 쓴다. 구조도 블록 9색(`--k-*`)과 LLM 계열 색(`--f-*`)은 채도를 눌러 도면 잉크 톤으로 두고, 키 컬러와 겹치지 않게 `--k-llm`은 회청색이다.
  - 형태: 모서리 2px(`--r-*`), 1px 괘선, 섹션 머리는 2px 검은 괘선 + 모노 라벨(`.sec-no`), 홈 페이지 목록(`.toc`)은 번호 대신 `#해시`를 단 셀 격자다.
  - 넣지 않는 것: 그라데이션 글자, 빛 번짐(glow), 유리 질감(backdrop-filter), 그림자, 떠오르는 hover, 알약 모양 칩, 히어로 순차 등장, 원형 테마 전환. 'AI가 만든 느낌'이 나서 뺐다. 다시 넣지 않는다.
- 모션: 섹션 단위 짧은 스크롤 등장, 페이지 전환, 추론 메모리 그래프 순차 그리기(눈금 → 장치 선 → bf16 선 → 점 → 양자화 점, 추론 자원 페이지에 들어올 때마다 다시 재생), 필터 전환(FLIP, 새 카드는 짧은 불투명도 전환만), 계산기 숫자 굴리기, 진행 막대, 맨 위로 버튼이 있다. 테마는 전환 효과 없이 바로 바뀐다.
  - 갤러리 카드와 구조도에는 스크롤 등장·블록 순차 등장 애니메이션을 걸지 않는다. 카드의 `content-visibility:auto`, IntersectionObserver, `document.fonts.ready` 뒤 구조도 다시 그리기와 겹치면 아래쪽 카드가 흐린 채로 굳거나 구조도가 빈 모눈 상자로 남는다(2026-12-11에 제거).
  - 테마를 바꾸는 순간에는 `html.theme-x`로 모든 transition을 끄고, 카드에는 `content-visibility:auto`를 걸어 화면 밖 카드를 그리지 않는다. 둘 중 하나라도 빼면 갤러리에서 테마 전환이 수백 ms씩 멈춘다.
  - `<head>`의 작은 스크립트가 `html.motion` 클래스와 저장된 테마(`vla-theme`)를 첫 화면 전에 정한다. `prefers-reduced-motion: reduce`이면 `motion`이 붙지 않아 모든 애니메이션이 꺼진다.
  - 렌더 점검 스크립트(`shot4.py`·`shot5.py`)는 `reduced_motion="reduce"`로 찍고, 요소를 찍기 전에 그 요소가 든 페이지로 해시를 옮긴다.

## 다국어 (en·ja·zh)
- 주소: 영어가 기본으로 사이트 맨 위 `/`(docs/index.html), 한국어 `/ko/`, 일본어 `/ja/`, 중국어(간체) `/zh/`. 예전 주소 `/en/`은 `/`로 넘기는 안내 페이지다. 메뉴의 언어 선택은 보던 페이지(해시)를 유지한 채 옮긴다.
  - 기본 언어는 `make_site.py`의 `DEFAULT`와 template.html의 언어 전환 코드(`LANG === "en"`), `build.sh`의 출력 경로가 함께 정한다.
- 방식: 로직(필터·판정)은 한국어 원문 데이터로 그대로 돌리고, 화면에 낼 때만 번역한다.
  - JS의 화면 문구는 `T("한국어")`, 숫자가 끼면 `T("모델 {0}개 중 …", n)`. 데이터 값은 `esc()`·`tx()`가 정확히 같은 문자열을 사전에서 찾아 바꾼다.
  - 데이터와 비교하는 값(분류·헤드·강화학습 상태 등)은 `T()`로 감싸지 않는다. 표시할 때만 `esc()`나 `tx()`를 쓴다.
  - 정적 HTML 문구는 빌드 때 `build/i18n_html.py`가 바꾼다.
- 파일: `i18n/source.json`(번역 대상 목록, 빌드가 다시 만든다), `i18n/glossary.json`(용어집), `i18n/<lang>.json`(번역 사전).
- 문구나 데이터를 고친 뒤:
  1. `./build.sh`를 돌리면 `[en 번역] FIX NEEDED`처럼 빠진 항목을 알려 준다(빠진 문구는 한국어로 나온다).
  2. 빠진 키를 `python3 build/i18n_check.py i18n/source.json i18n/en.json`으로 확인하고, 용어집을 따라 `i18n/<lang>.json`에 번역을 추가한다.
  3. 여러 개를 나눠 번역할 때는 `i18n/work/`(git 제외)에 `<lang>_*.json`으로 두고 `python3 build/i18n_merge.py <lang>`으로 합친다. `build/i18n_align.py`로 키와 번역이 어긋나지 않았는지 확인한다.
- 엑셀 비교표는 한국어만 있다.

## 링크 미리보기 이미지
- 링크를 메신저·SNS에 붙이면 뜨는 미리보기 이미지는 언어별 홈 첫 화면(라이트 테마)을 1200×630으로 찍은 `docs/assets/og-<lang>.png`다.
- `build/make_og.py`가 `./build.sh` 중에 다시 찍는다. Playwright가 없으면 건너뛰고 커밋된 이미지를 그대로 쓴다.
- 홈과 모델별 페이지 모두 `og:image`·`twitter:image`(`summary_large_image`)로 같은 언어의 이미지를 가리킨다.

## 모델별 페이지 (검색 노출용)
- 주소: 영어 `/m/<모델 id>/`, 다른 언어 `/<lang>/m/<모델 id>/`(`/ko/m/…` 등), 모델 목록 `/m/`·`/<lang>/m/`. `build/make_pages.py`가 `data.json`에서 JS 없는 정적 HTML로 만든다.
- 내용: 개요·구조·학습·추론·강화학습·베이스·비고 표, 논문·공식 페이지 링크, 같은 분류 모델, 이전·다음 모델. 페이지마다 canonical·hreflang·Open Graph·JSON-LD(TechArticle·BreadcrumbList)가 들어간다.
- 머리: 메인 메뉴와 같은 키 컬러 띠·브랜드 마크, 모델 목록·갤러리 링크, 언어 선택, GitHub 링크, 테마 버튼(`localStorage` `vla-theme`를 메인과 함께 쓴다).
- 2단 머리(820px 미만은 1단): 왼쪽은 이름·기관·분류 태그·데이터시트 사양 셀 4칸(파라미터·액션 헤드·제어 주기·가중치 공개, `spec()`)·요약·버튼, 오른쪽은 JS 없이 보이는 정적 SVG 구조도.
  - 구조도는 template.html의 `pipeline()`·`diagram()`을 `make_pages.py`로 옮긴 것이다. 둘 중 하나를 고치면 다른 쪽도 같이 고친다.
  - 글자 줄바꿈은 canvas 대신 글자 폭 표(`CW`, IBM Plex Sans KR과 대체 글꼴 중 큰 폭)로 계산한다. 블록 색은 `--k-*`·`--surface`·`--ink` 변수를 그대로 써서 테마를 따라 바뀐다.
- 표 항목명과 데이터 값은 갤러리와 같은 번역 사전(`i18n/<lang>.json`)으로 바꾼다. 이 페이지에만 쓰는 문구는 `make_pages.py`의 `PL`에 4개 언어로 있다.
- 색·글꼴은 template.html의 `:root` 토큰을 가져와 `docs/assets/model.css`에 쓴다. 가져가는 범위는 첫 `:root{`부터 `*{box-sizing:border-box}` 앞까지다. 그 뒤의 형태·모션 토큰(`--r-*`, `--ease`)은 메인 페이지 전용이다.
- 갤러리 카드의 '모델 페이지' 버튼과 표기 기준의 '모델별 사양 페이지 목록'이 이 페이지로 연결된다.
- `sitemap.xml`은 홈·모델 목록·모델 페이지 전체(언어별 980개 주소)를 담아 `make_pages.py`가 만든다. 기본 언어는 `make_site.py`와 `make_pages.py`의 `DEFAULT`를 같이 바꾼다.

## '내 장치' 추정 방식
- **메모리:** P×바이트 + 1 GB + 0.3 GB×P(B). 장치 메모리의 90%까지 쓸 수 있다고 보고, Jetson은 75%로 본다.
- **지연:** 가중치 읽기 시간과 연산 시간 중 큰 쪽(roofline)으로 계산한다.
  - 토큰형: 백본 1회 + 토큰 수 × 디코딩
  - flow·diffusion: 백본 1회 + K × 헤드
  - 회귀: 1회
- **상수:** `EST = {em 0.6, ec 0.6, c0 4 ms, ct 4 ms, emb 1.5}`.
  - 실측(template.html의 `ANCHORS`) 38건 중 추정 공식이 적용되는 37건으로 보정했다. 중앙값 오차는 1.37배이고, 26건이 2배 이내다.
  - 다시 보정하려면 `python3 research/devspec/calib.py`를 실행한다. 출력 첫 줄이 현재 상수의 오차다.
- **실측 우선:** 같은 장치의 실측이 있으면 그 값을 쓴다. 다른 장치면 가장 가까운 장치의 실측을 비율로 환산한다.
- **모델별 파라미터:** `est`는 `build_data.py`의 `est_params()`가 만든다(행동당 토큰 수는 `TOKN`).

## '내 장치로 학습' 추정 방식
- **GPU당 메모리:** 전체 파인튜닝 16 GB/B ÷ GPU 수(FSDP·ZeRO-3 가정), LoRA 2 GB/B + 어댑터(파라미터 1%) 상태, QLoRA 0.55 GB/B + 어댑터 상태, 액션 헤드만은 동결 백본 bf16 + 헤드 16 GB/B ÷ GPU 수. 여기에 활성값(배치 작게 2 GB + 1.5 GB/B, 보통 4 GB + 5 GB/B)을 더한다. 장치 메모리의 90%(Jetson 75%)까지 쓴다고 본다.
  - 활성값 상수는 openpi π0(LoRA 22.5 GB·전체 70 GB 이상), OpenVLA LoRA(배치 1 약 27 GB), GO-1(전체 약 70 GB) 보고값에 맞췄다.
- **시간:** 샘플당 연산 = 전체 6 × P × 토큰, LoRA 4 ×(QLoRA 1.3배), 동결 백본 2 ×. flow·diffusion 헤드는 토큰 64개로 본다. BF16 연산의 35%(Jetson은 ÷ `EST.emb`), 여러 장이면 90% 효율. 영상 world model은 시간을 계산하지 않는다.
- 액션 헤드만은 `est.kind`가 `iter`이고 헤드 크기(`Ph`)가 있는 모델만 계산한다. Jetson은 GPU 수를 1로 고정한다.

## 표기 규칙 (데이터를 고칠 때 지킬 것)
- **미공개 / 미확인:** 미공개는 1차 출처 어디에도 없다는 뜻이고, 미확인은 원문을 확인하지 못했다는 뜻이다. 추정하지 않는다. GPU-시간만 예외로, 장수와 시간이 둘 다 숫자일 때 곱해서 환산한다.
- **(2차) / † / A/B:** (2차)는 기사·타사 논문 등 2차 출처, †는 원문 대조를 못 한 값, A/B는 출처끼리 다른 값을 함께 적은 것이다.
- **서술:** 한국어 간결체로 쓰고, 모델·데이터셋·하드웨어 이름은 원문 그대로 둔다. '핵심 특징'은 '다.'로 끝나는 두 문장이다.
- **1차 출처:** 논문(arXiv), 공식 README, 모델 카드, 공식 블로그.
- **허용 값 목록:**
  - 구분(분류): `build_data.py`의 `ORDER`
  - 액션 헤드 종류: `HK`
  - LLM 계열: `FAM`
  - 베이스 종류: 고정 / 바퀴형 / 사족보행 / 휴머노이드 보행 / 비행 / 시뮬 전용
  - 베이스 제어 방식: template.html의 `BCATS`

## Git 규칙 (사용자 지정)
- 커밋 메시지는 add / update / fix / edit 중 하나로 시작한다. 예: `add: VLA 아키텍처 갤러리 페이지`
- 커밋과 푸시에 Claude를 기여자로 남기지 않는다.
  - Co-Authored-By 줄이나 'Generated with Claude Code' 문구를 넣지 않는다.
  - 세션 링크 줄(`Claude-Session: https://claude.ai/code/...`)도 커밋 메시지와 PR 본문에 넣지 않는다.
  - 커밋 작성자는 `yc424k <yc424k@gmail.com>`로 한다. 클라우드 세션은 기본 작성자가 Claude이므로 커밋 전에 `git config user.name yc424k`와 `git config user.email yc424k@gmail.com`을 설정한다.
  - `.claude/settings.json`의 `attribution` 설정으로 자동 서명도 꺼 두었다.

## GitHub Pages 배포
1. GitHub에 저장소를 만든다. 무료 계정은 Public이어야 Pages를 켤 수 있다. 조사 노트를 공개하고 싶지 않으면 `research/`를 빼고 올린다.
2. 이 폴더를 커밋하고 푸시한다.
3. 저장소 Settings → Pages에서 Source를 'Deploy from a branch'로, Branch를 `main`, 폴더를 `/docs`로 고른다.
4. 주소는 `https://<계정>.github.io/<저장소>/`가 된다.

## 남은 일 / 아이디어
- GitHub Pages 배포(위 절차).
- (선택) 카드 등장과 필터 전환 애니메이션. 정적 호스팅이라 CSS·JS 애니메이션에는 제약이 없다.
- '판정 불가' 89개 모델의 파라미터 수 보강. 크기 공개 자료가 나오면 행의 파라미터·파라미터(B)를 채운다.
- claude.ai Docs의 초기 보고서에는 강화학습, 논문, 모바일 베이스, 내 장치 내용이 반영되지 않았다.
- 새 모델을 추가할 때:
  1. `research/mobile/SPEC.md` 형식의 레코드를 `gallery/new_models.json`에 덧붙인다. `build_data.py`가 166번 이후 행으로 붙인다.
  2. 근거 링크는 `parts/sources_w8.md`에 추가한다. 공식 저장소·가중치·학습 GPU가 있으면 `gallery/github.json`·`hf.json`·`train_gpu.json`에도 넣는다(키는 `build_data.py`의 `slug()`로 만든 모델 id).
  3. 기준일을 새 모델을 추가한 날짜로 바꾼다. 자동으로 바뀌지 않는다.
     - 홈 첫 화면: `gallery/template.html`의 '로봇 Vision-Language-Action(VLA) 모델 비교표 · YYYY년 M월 D일 기준'. 이 문구는 번역 사전의 키이므로 `i18n/en·ja·zh.json`의 같은 키와 번역문의 날짜도 함께 바꾼다.
     - 엑셀: `build/make_xlsx2.py`의 '기준일' 행.
     - 이 문서 '한눈에'의 기준일 목록에 추가한 모델과 날짜를 한 줄 더한다.
  4. 모델 수를 바꾼다. `gallery/template.html` 맨 위 `<title>`·`description`(번역 사전 키도 함께), `README.md`, 이 문서의 '모델 N개'와 각 json 파일 개수, sitemap 주소 수(모델 1개당 4개).
  5. `./build.sh`로 다시 만들고, `[en 번역] FIX NEEDED`가 나오면 위 '다국어' 절차대로 번역을 채운 뒤 다시 빌드한다.
