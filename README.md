# Robot VLA Gallery

**Comparison gallery of 229 robot Vision-Language-Action (VLA) models, 2022–2026: architecture, backbone LLM, action head, training compute, inference memory. EN/KO/JA/ZH.**

- **Website:** https://vla-gallery.is-a.dev/ · [한국어](https://vla-gallery.is-a.dev/ko/) · [日本語](https://vla-gallery.is-a.dev/ja/) · [中文](https://vla-gallery.is-a.dev/zh/)
- **Topics:** `vla` · `vision-language-action` · `robotics` · `embodied-ai` · `robot-learning` · `robot-manipulation` · `humanoid` · `foundation-models`

[![Robot VLA Gallery](docs/assets/og-en.png)](https://vla-gallery.is-a.dev/)

## Why

Interest in VLA models is growing fast, but the practical facts are scattered across papers, READMEs and model cards: which GPU is enough to run a model, how much compute it took to train, and what sets it apart. This gallery puts those facts side by side so you can compare models on one page.

## What you can do

- **Compare models.** Each of the 229 models has a card with an architecture diagram, backbone LLM, action head, paper link, official GitHub and Hugging Face repositories.
- **Check training cost.** Training accelerators, GPU count, duration, GPU-hours, steps and dataset size, with filters by GPU type and training stage.
- **Check inference cost.** Reported device, speed and memory, plus a memory calculator for different precisions.
- **Find models for your hardware.** Pick a device (24 GPUs and Jetson boards) and a target Hz to see which models can run on it, or which you can fine-tune with full, LoRA, QLoRA or head-only training.
- **See how models are trained and deployed.** Where reinforcement learning is used, and how the mobile base is controlled.
- **Read one page per model.** Static pages without JavaScript at `/m/<model id>/`.

Scope: manipulation, humanoid whole-body control, mobile manipulation and navigation.

## Data and sources

- Every figure comes from a primary source: the paper (arXiv), official README, model card or official blog. The 725 source links are in the 'Sources' sheet of the Excel table.
- Missing values are marked as undisclosed. Nothing is estimated, except GPU-hours when both GPU count and duration are reported.
- Values from secondary sources are marked `(2차)`, and conflicting values from different sources are listed together as `A/B`.
- The 'My device' speeds are calculated, not measured. Against 37 published measurements the median error is about 1.4×.
- Excel table (Korean): [`reports/로봇 VA VLA 모델 비교표.xlsx`](reports/)

## Corrections and new models

Found a wrong number or a missing model? Open an issue or a pull request with a link to the primary source. Model data lives in `gallery/` and `parts/`. Edit the source files there, not `gallery/data.json` or `docs/`, which the build regenerates.

## Build

```bash
./build.sh
```

Requires `python3` and `openpyxl`. The build merges the source files into `gallery/data.json` and regenerates the site in `docs/` (served by GitHub Pages) and the Excel table. Playwright is optional and only used to refresh the link preview images.

| Path | Contents |
|---|---|
| `gallery/template.html` | The page itself (HTML, CSS and JS in one file) |
| `gallery/`, `parts/` | Model data and source links |
| `i18n/` | Translation dictionaries (en, ja, zh) and glossary |
| `build/` | Build scripts |
| `docs/` | Generated site |
| `reports/` | Excel comparison table |

## License

- **Code** (`build/`, `build.sh`, `gallery/template.html`, `gallery/*.py`): [MIT](LICENSE)
- **Data and documentation** (`gallery/*.json`, `parts/`, `i18n/`, `reports/`, and the comparison data and text in `docs/`): [CC BY 4.0](LICENSE-DATA). Please credit this repository or https://vla-gallery.is-a.dev/.
- Rights to each model's paper, architecture and figures belong to the original authors. This repository organizes that information with citations.

---

## 한국어

2022~2026년 로봇 VA·VLA 모델 229개를 구조도 카드로 비교하는 정적 웹페이지와 엑셀 비교표입니다. 매니퓰레이션, 휴머노이드 전신 제어, 모바일 매니퓰레이션, 내비게이션 모델을 다룹니다.

- **페이지:** https://vla-gallery.is-a.dev/ko/
- **엑셀 비교표:** `reports/로봇 VA VLA 모델 비교표.xlsx`
- **다시 만들기:** `./build.sh` (python3, openpyxl)

### 페이지에서 볼 수 있는 것
- 모델별 구조도, 논문 링크, 백본 LLM, 액션 헤드, 학습 GPU·시간·데이터
- 추론 장치·속도·메모리, 추론 메모리 계산기
- 내 장치(GPU·Jetson)로 쓸 만한 속도가 나오는 모델과 파인튜닝할 수 있는 모델 추정
- 강화학습 사용처와 모바일 베이스 제어 방식
- 두 모델 비교, 모델별 사양 페이지

### 수치와 출처
- 수치는 각 모델의 논문, 공식 README, 모델 카드, 공식 블로그에서 가져왔고, 출처 725건은 엑셀 '출처' 시트에 있습니다.
- 값이 없으면 '미공개'로 두고 추정하지 않았습니다. 2차 출처 값에는 '(2차)'를 붙였습니다.
- '내 장치' 속도는 실측이 아니라 계산값입니다. 실측 37건과 비교한 오차는 중앙값 약 1.4배입니다.

### 수정 제안
틀린 수치나 빠진 모델이 있으면 1차 출처 링크와 함께 이슈나 PR을 올려 주세요.

### 라이선스
- **코드:** [MIT](LICENSE)
- **데이터·문서:** [CC BY 4.0](LICENSE-DATA). 쓸 때는 출처로 이 저장소나 https://vla-gallery.is-a.dev/ 를 밝혀 주세요.
- 각 모델의 논문·구조·수치에 대한 권리는 원저작자에게 있고, 이 저장소는 그 내용을 출처와 함께 정리한 것입니다.
