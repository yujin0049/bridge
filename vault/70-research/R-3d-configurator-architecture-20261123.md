---
type: research
status: active
module: M-gov-modular-furniture
tags: [research, 3d-configurator, parametric, modular-furniture, bom, quote-pdf, configuration-id, three-js, blender, visual-qa, 2026]
source: modelwright.de/en/guides/furniture-configurator-implementation (2026-11-15 확인) · 3dconfigurator.dev/blog/modular-furniture-3d-configurator (2026-11-14 확인) · jpiedra.com/en/3d-kitchen-configurator-case (2026-11-15 확인) · inknalgorithm.com (2026-11-21 확인) · x.com/rewind02/status/2124835573646995461 (2026-11-23 열람) · 3d-asset.com/guides/draco-vs-meshopt-glb-compression (2026-11-05) · smirnov-artur.github.io/demo/glb-optimize · davideprati.com/blog/2026-11-16-quickly-compress-textures-and-meshes-with-ktx2 · github.com/mrdoob/three.js/releases (r187 2026-10-30) · threejs.org/manual/pages/webgpurenderer · github.com/mrdoob/three.js/wiki/Migration-Guide (2026-11-19) · cdn.jsdelivr.net/npm/three@0.187.0/build (전송 실측 2026-11-27) · github.com/mrdoob/three.js/pull/34585 (merged 2026-09-18, 1차 직접 열람 2026-11-28) · jonasauernhammer.com/articles/designing-vitras-flagship-configurator (2026-10-24) · hilostudiolab.com/en/lab/chair-configurator (2026-10-15) · simplio3d.com/case-studies/zdesk-office-furniture-configurator (2026-10-19) · vendry.io/case-study/design-within-reach (2026-11-10)
created: 2026-11-23
---

# R-3d-configurator-architecture-20261123 — 모듈 가구 컨피규레이터는 「모델링」이 아니라 「규칙 + ID」다

`🕷️ 사업 실전 정보 자동 크롤링` 2026-11-23 21:00 회차(4회차) — **3D 웹 컨피규레이터 아키텍처** 갈래.
이 노트는 [[M-gov-modular-furniture]] 「3D 커스터마이저」 스펙(F10~F13)과 [[R-3d-showroom-benchmarks-20261122]](전환·계측)의 **구현 쪽 빈칸**을 채운다 — **무엇을 모델링하고 무엇을 코드로 계산하는지**, 결과물을 **어떻게 하나의 ID로 묶는지**.

**발주 아님** — 설치·계약·계정 0건. **F1~F18·D1~D24 결정과 티어·단가 불변**(이번 회차는 구현 방법만 고정).

## 0. 3줄 결론

1. **형태가 유기적이면 모델을 조립하고, 격자·모듈이면 규칙으로 계산한다.** 소파·의자는 사전 모델링 파츠, 선반·데스크·수납·부스는 **코드가 치수를 다시 계산**한다. 우리 2020 프로파일 모듈 가구는 **전부 후자**다 `[확인·2차]`.
2. 컨피규레이터의 최소 단위는 색상 피커가 아니라 **⑴ 모듈 ⑵ 규칙(+안 되는 이유를 문장으로) ⑶ 모듈별 가격 ⑷ 결과물(사양서·공유 링크)** 4개다. 넷이 **같은 데이터**에서 나와야 "보여준 조합 = 만들 수 있는 조합"이 된다 `[확인·2차]`.
3. 제작까지 이어지려면 **단일 `Configuration ID`** 가 브라우저→견적→BOM→제작을 관통해야 하고, **도어·서랍 열림 반경·벽 간섭**을 규칙으로 막아야 한다. 그리고 **AI는 만드는 쪽이 아니라 검수하는 쪽**에 쓴다(4절) `[확인·2차]`.

## 1. 무엇을 모델링하고 무엇을 계산하나 (Modelwright · 2026-11-15)

출처: `https://modelwright.de/en/guides/furniture-configurator-implementation/`(에이전시 기술 가이드, 8개 예제 데모 기준).

| 대상 | 방식 | 대가 | 우리 SKU | 태그 |
|---|---|---|---|---|
| 유기적 곡선(소파 모듈·의자 파츠) | **사전 모델링 파츠를 브라우저에서 조립** | 새 형태마다 새 모델링 | 해당 없음 | `[확인·2차]` |
| 격자·모듈(키친·선반·부스·리셉션) | **코드 build rule로 지오메트리 생성** — 길이·모듈 크기를 바꾸면 재계산 | 규칙을 완전히 서술해야 함 | **2020 프로파일 데스크·선반·수납·협탁 전부** | `[확인·2차]` |

- **색·소재·모듈·규칙은 코드가 아니라 데이터 파일에** 둔다. 시즌마다 소재·전면·모듈이 바뀌므로, 데이터로 빼야 새 컬렉션마다 개발자를 부르지 않는다 `[확인·2차]`.
- **도면 규칙 4개** — ⑴ 진짜 단면(높은 벽은 낮게 잘라 자른 단면으로) ⑵ 색 구역(동선·문·직원/방문객) ⑶ **이름 붙은 치수**(`Depth 1.40 m`처럼 단위·라벨 있는 값, 이름 없는 숫자는 질문을 만든다) ⑷ 작은 화면에선 라벨 수를 줄이고 3D에는 폭·동선만 `[확인·2차]`.
- **PDF 함정** — HTML로 3D 위에 그린 라벨은 **PDF 이미지에 따라 들어가지 않는다** → PDF에는 **캡션으로 값(수량·폭·높이)을 넣는다** `[확인·2차]`. 우리 견적 PDF 규칙으로 그대로 채택.
- **모바일·로드** — 폰에서는 **탭 뒤에**(스틸 이미지 위에서) 3D 로드, 움직일 때만 렌더, 반복 파츠(의자 다리·선반)는 인스턴싱. 같은 그룹 구형 데모가 **2.4~5.5MB**(3D 라이브러리 포함·CDN 압축 전) `[확인·2차]`.
- **접근성·프라이버시** — 컨트롤 **최소 44px**, reduced-motion 존중, 결과를 **텍스트로도** 제공. 부스·리셉션 데모는 **런타임에 서드파티를 부르지 않고 폰트도 셀프호스트**, 사용 계측은 **컨트롤 이름만** 기록 `[확인·2차]`. → 우리 쇼룸의 계측(`config_start`·`quote_pdf`·`lead_send`)과 충돌 없음.
- **라이트는 프레젠테이션이지 조명 설계가 아니다** — 주/야·가구 있음/없음을 **미리 구운 레이어**로 토글(2절 Piedra 사례와 같은 방법) `[확인·2차]`.

## 2. 4요소 (3dconfigurator.dev · 2026-11-14) + 실측 구현 노트 (Javier Piedra · 2026-11-15)

**4요소** — 출처: `https://www.3dconfigurator.dev/blog/modular-furniture-3d-configurator`(Bagus Aji, 2026-11-14).

| 요소 | 정의 | 예 (그들 데모) | 태그 |
|---|---|---|---|
| **모듈** | 사고파는 최소 단위 + 자기 치수·부품코드 | 좌석·체이스·코너·암 / 베이·선반·도어·서랍 | `[확인·2차]` |
| **규칙 + 사유** | 어떤 모듈이 어디에 붙나·최소/최대 개수. **불가 사유를 문장으로** | "직선 소파에는 좌·우가 없습니다" | `[확인·2차]` |
| **모듈별 가격** | 기본가 + 고정/비율 업그레이드, 표준품은 "포함" 표기 | 좌석 수 × 단가 + 팔 + 원단 등급 + 다리 | `[확인·2차]` |
| **결과물** | 사양서 인쇄뷰 + **같은 구성으로 다시 열리는 공유 링크** | "View specification" · "Copy share link" | `[확인·2차]` |

- **개발자에게 줄 준비물 5개에 3D 파일이 없다** — ⑴ 모듈 목록(치수·부품코드) ⑵ 궁합표 ⑶ 가격표 ⑷ 소재·마감 ⑸ 견적 흐름. **이미 우리 견적서·BOM에 있는 것**이다 `[확인·2차]`.
- 벤더가 인용한 사례(MOEBE "컨피규레이터가 선반 매출의 큰 부분")는 **한 브랜드·한 플랫폼의 경험**이다 → 우리 지표로 쓰지 않는다 `[확인·2차·벤더 인용]`.

**실측 구현 노트** — 출처: `https://jpiedra.com/en/3d-kitchen-configurator-case/`(자작 데모, 2026-11-15 게시). 스택 **Blender(Cycles) + Three.js + TypeScript + Vite + gltf-transform + meshoptimizer + Netlify**.

- **라이트맵을 레이어로 굽는다** — 햇빛/램프/스포트라이트를 **따로** 구워 브라우저가 합산 → **주/야 토글이 재계산 없이** 동작하고, 마감을 바꿔도 그림자가 유지된다. 빈 집은 가구 그림자 없는 레이어를 따로 `[확인·2차]`.
- **범위** — **15개 표면에 걸쳐 74개 마감**, 스타일 4종(바닥~램프 일괄), **Split-screen 비교**(같은 뷰·양쪽 스타일·각 예산), 치수 표시, 요약(항목별 가격·합계·링크 복사·PDF·문의) `[확인·2차]`.
- **실측(Lighthouse 13.5 · 2026-11-15 · 라이브 사이트)** — 모바일 **LCP 44.5초 → 2.0초**, 성능 **47~53 → 88~91**, 데스크톱 **8.6초 → 0.6초 · 72 → 97**, 모바일 전송 **14.3MB → 6.0MB**, 초기 JS **195KB** `[확인·2차·글쓴이 실측]`.
- **어떻게 줄였나(그대로 배낄 6개)** — ⑴ 첫 화면 먼저 그리고 ⑵ 반사는 GPU에서 ⑶ 셰이더 병렬 컴파일(전엔 1초 가까이 멈춤) ⑷ 텍스처 배치 업로드 ⑸ 야간 조명·정원은 필요할 때 ⑹ 모델·텍스처 경량화 `[확인·2차]`.
- → **결론: "렌더 같은 품질 + 웹 같은 로드"는 가능하다.** 우리 1호 쇼룸([[M-b2b-reels]] 시그니처, three.js r158 단일 HTML)의 다음 측정 항목을 **LCP·전송량**으로 잡는다 `[설계]`.

## 3. 제작까지 이어지는 규칙 — 스냅·간섭·ID (Ink & Algorithm · 2026-11-21)

출처: `https://inknalgorithm.com/interactive-3d-furniture-modular-kitchen-configurators-real-time-room-placement-ar-erp-pricing-2026-guide/`(Sami Ullah).

- **Parametric Snapping** — 모듈마다 **연결점(connection point)** 과 이웃·방향·치수·최소 여유·부품코드·가격 키를 메타데이터로 갖고, 드래그하면 **스냅 미리보기 → 검증 → 확정**. Three.js/PlayCanvas는 그리기만 하고 **규칙은 별도 규칙 서비스**가 판정 `[확인·2차]`.
- **간섭·여유** — 서랍 인출 공간, 도어와 벽·옆 손잡이 충돌, 키친 작업 동선. 안 되는 배치는 **평문으로 설명**(조용히 거부하지 않는다) `[확인·2차]`. → 우리 §1 규칙("색만으로 알리지 않는다")과 같은 결론.
- **단일 `Configuration ID`** — 모듈·치수·마감·방향·가격 참조·**규칙 버전**을 담아 **브라우저 → 견적 → 승인 → 주문 → 제작**이 같은 결과를 다시 연다. 견적·제작·CS가 같은 화면을 보는 유일한 방법 `[확인·2차]`.
- **성능 예산** — 첫 3D 페이로드 **2MB 안팎**(가능한 제품), Draco·KTX2/Basis·인스턴싱·LOD, **선택된 마감만** 고해상도 로드, 실기(모바일 Safari·Chrome)에서 프레임·메모리·발열 테스트 `[확인·2차]`.
- **데이터 흐름 5단** — 브라우저 상태 → 규칙 서비스 → 커머스 API → **ERP/CPQ(가격·BOM·리드타임)** → 주문에 ID 저장 `[확인·2차]`. **우리판 = `bom.json` + 재단 리스트 CSV**(ERP를 사지 않고 파일로 같은 자리를 채운다) `[설계]`.

## 4. AI는 만드는 쪽이 아니라 검수하는 쪽 — `@rewind02` Visual QA 루프 (2026-11-23 12:00 UTC)

원문: `https://x.com/rewind02/status/2124835573646995461` — Blender + MCP + Claude Code로 실사 풍 기차역을 만든 **9단계 워크플로**.

- 7단계 **"claude code: a visual qa sub-agent renders the shot and lists what looks fake"** — **렌더를 뽑아 "가짜로 보이는 것" 목록을 내는 검수 서브에이전트** `[확인·열람]`.
- 8단계 **"you: one specific fix request per round"** — 예: *"기둥 때가 너무 고르다, 바닥에 줄무늬를 넣어라"*. 글쓴이가 강조한 규칙 1개: **"make it more real" 같은 추상 지시 대신 회차당 구체 수정 1건** `[확인·열람]`.
- 1단계는 **참조 사진 수집**, 2단계는 `claude.md` **룰북**("외부 3D 모델·텍스처 사진 금지, 절차적 노드만") — **AI에게 규칙을 먼저 주고, 결과는 검수로 거른다** `[확인·열람]`.
- 검증 방식: 비로그인 원문 URL은 **403** → X 검색 결과의 글 본문으로 읽었다. 같은 계정의 다른 워크플로 글(`2026-11-11`, 들러붙은 조인을 3D 뷰포트에서 확인하라는 글)과 **같은 태도**(뷰포트를 직접 열고, 문제 1건씩) `[확인·열람]`.
- **우리 적용** — 가구 렌더·쇼룸 캡처를 **검수 서브에이전트가 먼저 훑어 「가짜로 보이는 것 목록」** 을 뽑고, 유진 님이 **회차당 1건**만 지시한다. [[M-agent-loop-graph]] **N4(검증)의 이미지판**이고, **V0~V5를 대체하지 않는다** `[설계]`.
- **하지 않는 것** — AI가 **좌표·형상을 만들게** 하기(기존 F6·파이프라인 「하지 않는다」 유지). 이 사례도 모델링은 MCP를 통한 **코드**이고, 채택 판단은 사람이 한다 `[확인·열람]`.

## 4.5 페이로드 예산 — 압축 코덱보다 「전송 후 크기」와 「텍스처」가 먼저다 (2026-11-25 21:00 크롤링)

> §2의 Piedra 실측(14.3MB→6.0MB · LCP 44.5→2.0초)이 **"얼마나 줄였나"** 였다면, 이 절은 **"무엇이 실제로 줄어드는가"** 다. 3D Asset 가이드(2026-11-05)가 **같은 모델을 5가지 인코딩으로 돌려 gzip -9·Brotli 11까지 측정**한 표와, 다른 작성자의 재현 실험 2건을 대조했다. `[확인·2차·실측]`

### 4.5-1. 반직관 1 — 압축 안 한 GLB도 Brotli를 만나면 1.7배 차이로 좁힌다

| Cozy village(239,802 삼각형·305 메시·텍스처 264KB) | 파일 | gzip -9 | **Brotli 11** |
|---|---|---|---|
| 무압축 | 12.8MB | 2.97MB | **1.82MB** |
| Draco | 1.74MB | 1.23MB | **1.08MB** |
| Meshopt(glTF Transform) | 2.63MB | 1.31MB | **1.12MB** |
| Meshopt(gltfpack -cc) | 2.09MB | 976KB | **855KB** |

- **디스크 1위는 Draco(원본의 14%)지만 전송량 차이는 1.82MB vs 1.08MB** 로 줄어든다 — float 배열이 규칙적이라 무압축본도 Brotli에서 크게 줄기 때문이다. **"GLB 12MB"를 그대로 겁먹을 필요가 없다**: 서버가 **Brotli 11로 미리 압축**해 두면 1.8MB다.
- **Brotli가 켜져 있으면 Meshopt가 Draco를 이긴다**(855KB < 1.08MB). Draco는 자체 엔트로피 코딩이라 추가 압축 여지가 38%뿐이고, Meshopt는 **일반 압축기로 마무리되게** 배치된다.
- **난점:** glTF Transform의 `quantize()`는 **TEXCOORD가 0~1 밖이면 그 UV를 건너뛴다**(타일 텍스처) → JSON이 커진다(479KB vs gltfpack 292KB). gltfpack은 `KHR_texture_transform`으로 스케일을 옮겨 처리한다.

### 4.5-2. 반직관 2 — 텍스처가 코덱 선택보다 크다

- T-72 탱크: 4.17MB 중 **PNG 1.86MB**. Draco로 지오메트리 2.12MB→266KB(87%↓)여도 **전송량은 2.36→2.02MB(14%↓)** 에 그쳤고, **5가지 인코딩이 전부 2.00~2.09MB** 로 붙었다 → **텍스처를 WebP/KTX2로 바꾸는 것이 코덱 선택보다 크다**(같은 모델 WebP+Draco = 1.59MB).
- **애니메이션이 있으면 Draco는 손을 못 땐다** — 10클립 169KB가 그대로 남아 파일의 65%가 됐다. Meshopt(`EXT_meshopt_compression`)는 **버퍼 뷰 단위**라 애니메이션도 압축한다(169→55KB, gltfpack 34KB·30fps 리샘플·회전 12bit).

### 4.5-3. 반직관 3 — 압축은 렌더를 깨뜨릴 수 있다 (검수 규칙)

- 다른 실측(41.0MB→12.8MB 최적화 패스, `smirnov-artur.github.io`): **Meshopt의 8bit 옥타헤드럴 노멀이 `KHR_materials_transmission` 유리를 죽였다** — 투명 구체가 **어둡고 각진 덩어리**로 변했는데 **크기 리포트는 "성공"** 이라고 말했다. Draco는 노멀을 f32로 둔 탓에 유리가 살아남았다 `[확인·2차·실측]`.
- **우리 규칙:** ⑴ **아크릴·스모크·유리(전송 재질)가 들어간 모델은 노멀 8bit 금지** — 우리 1호 SKU가 정확히 이 재질이다 ⑵ **최적화 전/후를 나란히 렌더해 눈으로 비교**, 리포트 숫자만으로 승인 금지 ⑶ 이 비교는 §4의 **Visual QA 루프**에 그대로 붙는다(회차당 수정 1건).

### 4.5-4. 우리 1호에 적용 — 예산 3줄

1. **첫 페이로드 2MB 안팎**(기존 유지) — 우리 모델은 **텍스처가 거의 없는 절차적 지오메트리**라 초과분은 거의 **삼각형 수·메시 수·JSON 청크**다 → 넘치면 **코덱을 바꾸지 말고 면 수를 먼저 줄인다** `[설계]`.
2. **정적 호스팅은 Brotli 11 사전 압축**으로 건다(`.br` 또는 CDN). 현 데모가 **68,246 bytes · gzip 21,046** 인 것처럼, 우리 산출물은 **압축 후 크기**로 관리한다 `[확인]`.
3. 아크릴·스모크 패널이 들어간 납품본은 **Draco 또는 무압축+Brotli**만 쓰고 **Meshopt 노멀 8bit는 쓰지 않는다**(4.5-3). 출하 전 **1:1 렌더 비교 1회**.

### 4.5-5. 호스팅이 압축을 안 하면 결론이 뒤집힌다 — `model/gltf-binary`는 기본 압축 목록에 없다 (2026-11-26 09:00 크롤링)

> 4.5-1의 **"Brotli를 켜면 Meshopt가 Draco를 이긴다"** 는 **호스트가 실제로 GLB를 압축해 줄 때만** 성립한다. 그 전제를 이번에 확인했다 — **우리 호스팅 후보(Cloudflare Pages)에서는 기본값으로 성립하지 않는다.** `[확인·공식+실측]`

- **공식 문서:** Pages는 *"Pages will also serve Gzip and Brotli responses whenever possible"* 라고 적는다(`developers.cloudflare.com/pages/configuration/serving-pages/`). 그러나 압축 대상은 **콘텐츠 타입 목록**으로 정해지고, 그 목록(`developers.cloudflare.com/speed/optimization/content/compression/`)에 **`model/gltf-binary`가 없다**(`application/wasm`·`text/*`·`application/json` 등은 있다) `[확인·공식]`.
- **실측 3건이 같은 말을 한다** `[확인·2차·실측]`:

| 측정 | 헤더 결과 | 크기 |
|---|---|---|
| KeepOnFirst(2026-07-27, Pages 라이브) | `index.js` = `content-encoding: br` / **`.glb`(`model/gltf-binary`) = 없음** | 로컬 brotli: **2,926KB → 293KB(−90%)** · 1,329KB → 567KB(−57%) |
| Gaitkit(2026-10-25, Workers) | GLB가 **어떤 Accept-Encoding에도 비압축** | 빌드에서 `.gz` 쌍 생성 + Worker가 `Content-Encoding: gzip` → **394KB → 52KB(7.6배)** · 카탈로그 **203MB → 25MB** |
| `jcfischer/seelite` 이슈 #832(2026-10-14, pages.dev·farbetween.ch `curl -D -`) | `.glb` = `none` · `main-*.js` = `br` · `.bin`도 `none` | `_headers`에는 **압축 설정이 없다** · Compression Rules는 **프록시 존** 필요 · 타입을 `application/wasm`으로 **속이는 법은 untested·비권장** |

- **함의 3개:**
  1. **압축은 공짜가 아니다.** 그대로 두면 무압축 GLB가 전송되고, 위 표처럼 **"1.8MB 예산"이 실제로는 12.8MB**가 된다. 4.5-4의 2번 문장(*"정적 호스팅은 Brotli 11 사전 압축으로 건다(`.br` 또는 CDN)"*)은 **"CDN이 알아서 해준다"가 아니라 "직접 걸거나 계측한다"** 로 읽어야 한다.
  2. **Meshopt vs Draco의 결론도 조건부다.** 서버 압축이 없으면 Meshopt의 "일반 압축기로 마무리" 이점이 사라지고 **자체 엔트로피 코딩인 Draco가 전송에서 유리해질 수 있다**(파일 자체는 Draco 1.74MB < Meshopt 2.63MB). 즉 **코덱 결정 전에 호스팅 압축 여부를 먼저 계측**한다.
  3. **해법은 2가지뿐이다** — ⑴ 빌드에서 `.br`/`.gz`를 같이 만들고 **Worker·Pages Function이 `Content-Encoding`을 붙여** 내보낸다(V8 `encodeBody: 'manual'`처럼 **재압축 금지** 표시 필요) ⑵ 압축을 해 주는 다른 호스트를 고른다. **`_headers`만으로는 안 된다.**
- **우리 규칙(F11 결정 전):** ① 배포 후 `curl -D - -H 'Accept-Encoding: br, gzip' <url>.glb` 로 **`content-encoding`을 눈으로 확인**한다 — 없으면 "Brotli 예산"은 없는 것이다 ② F11 비교표에 **3문항**을 넣는다: **`model/*` 압축 여부 / `.br` 업로드 + 헤더 설정 가능 여부 / Worker·Function 경유 가능 여부** ③ 데모 단일 HTML(현재 **68,246 bytes · gzip 21,046**)처럼 **작은 정적 파일은 문제가 아니고**, **GLB가 커지는 순간** 이 항목이 원가·체감속도를 바꾼다 `[설계]`.

### 4.5-6. KTX2는 "파일"이 아니라 "GPU 메모리"를 줄이는 도구다 (Khronos 공식)

- **공식 수치(Khronos `3D-Formats-Guidelines` KTX Artist Guide)** `[확인·공식]`:

| 자산 | 원본(JPG/PNG) | KTX2 | 파일 | GPU 메모리 |
|---|---|---|---|---|
| StainedGlassLamp(Wayfair) | **13MB** / **96MB** | **10MB** / **21MB** | **81%** | **22%** |
| Duck(Sony, 512² 1장) | 118KB / 1.5MB | **116KB** / **277KB** | **2%** | **82%** |

→ **파일 크기는 거의 안 줄 수도 있다.** Khronos가 직접 *"파일 크기는 JPEG와 비슷하지만 더 클 수 있다"*, *"단일 모델 전시라면 파일 크기를 줄이는 **WEBP·JPEG가 더 나은 선택**일 수 있다"* 라고 적는다. KTX가 유리한 자리는 **다중 자산 씬(룸 플래너·게임 레벨·제품 컨피규레이터)** 이다.
- **코덱 2종 선택 규칙** `[확인·공식]`: **ETC1S** = 단색·저변화(UI·툰)에 강하고 **복잡·채도 인접 텍스처에는 블록 아티팩트** / **UASTC** = 고대비·패킹 텍스처(**ORM·노멀·clearcoat/transmission**)용. → **우리 스모크 아크릴의 전송(transmission) 맵은 UASTC 쪽**이다. 게다가 **부드러운 그라디언트를 4×4 블록으로 자르면 경계가 눈에 띈다**(문서: UV를 4×4 격자에 맞추라) — **스모크 패널의 은은한 그라디언트가 바로 그 위험**이다 `[확인·공식 → 설계]`.
- **용량 산수:** UASTC는 **4×4블록당 16바이트** `[확인·공식]` → **1024×1024 1장 ≈ 1MB**(65,536블록×16B), 밉맵 포함 시 약 1.33배 `[계산]`. 즉 **텍스처 1장이 우리 예산 2MB의 절반**을 먹을 수 있다.
- **런타임(three.js):** `KTX2Loader.setTranscoderPath()` + **`.detectSupport(renderer)`** 를 반드시 호출하고 `GLTFLoader.setKTX2Loader()`로 붙인다. `detectSupport`를 빼거나 트랜스코더 파일을 안 복사하면 **텍스처가 조용히 사라진다** `[확인·공식]`.
- **우리 판단** `[설계]`: ⑴ **1호 단일 모델·텍스처 거의 없음(절차적 지오메트리)** → **KTX2는 지금 단계의 레버가 아니다. 텍스처가 생기면 WebP 먼저.** ⑵ KTX2는 **(a) 방 플래너·컬렉션처럼 자산이 여러 개**이거나 **(b) 모바일 GPU 메모리·업로드 지연이 실제로 병목**일 때 도입한다. ⑶ 도입 시 **ETC1S 밴딩 / UASTC 용량**을 1:1 렌더로 비교하고, 4.5-3의 **"리포트 성공≠화면 성공"** 규칙을 그대로 적용한다.

### 4.5-7. 투과(transmission)는 「예쁜 유리」가 아니라 「불투명 패스를 한 번 더」다 — `transmissionResolutionScale` (2026-11-26 21:00 크롤링)

> **왜 이 절인가:** 우리 1호 SKU의 차별점이 **스모크 아크릴 상판**이다. 그 재질을 "진짜 유리처럼" 만들려면 `transmission`을 켜게 되고, 그 순간 **비용 구조가 바뀐다.** 이번에 three.js 소스·문서·이슈를 직접 열어 확인한 사실을 적는다. **F10~F13·티어·단가 무변경** — 구현 규칙만 추가.

- **구조(문서·이슈 공통)** `[확인·공식]`: `MeshPhysicalMaterial`에 **`transmission > 0`인 오브젝트가 하나라도 있으면** three.js는 **불투명 오브젝트를 두 번 그린다** — ① 전송용 렌더 타깃 ② 본 렌더. 결과적으로 **draw call·삼각형 수가 2배**가 된다(큐브 2개만 있는 빈 씬에서도 동일). `donmccurdy`(three.js 메인테이너)도 *"Transmission is an exception, since there's an additional pass required **regardless of the size of the object**"* 라고 적는다 → **패널이 화면의 일부만 차지해도 비용은 전액**이다 `[확인·2차]`.
- **공식 노부(직접 읽은 문서 원문)** `[확인·공식]`: `renderer.transmissionResolutionScale` — *"The normalized resolution scale for the transmission render target, measured in percentage of viewport dimensions. Lowering this value can result in **significant performance improvements** when using `MeshPhysicalMaterial#transmission`. **Default is 1**."* (`threejs.org/docs/pages/WebGLRenderer.html`)
- **구현과 산수** `[확인·코드]`: r172 소스는 `transmissionRenderTarget.setSize(viewport.w × scale, viewport.h × scale)` → **픽셀 수는 scale²** 로 줄어든다. **0.5 → 1/4**, **0.33 → 약 1/9**. 예제 `webgl_materials_physical_transmission`이 GUI로 **0.01~1**을 노출한다(기본 1).
- **버전 조건 — 우리 데모는 이 노브가 없다** `[확인·코드]`: 병합은 **PR #30018**(2024-12-09 머지) → **r172(2024-12-31)** 에 들어갔다. **r172 소스에 `this.transmissionResolutionScale = 1.0`, r158 소스에는 0건**. 우리 쇼룸 데모는 **`three@0.158.0`** → 지금 상태에서 `transmission`을 켜면 **줄일 방법 없이 2배 비용**이다.
- **우리 데모는 지금은 안전한 경로** `[확인·우리 자산]`: `docs/showroom-3d-demo-v1.html`의 스모크·프로스트 판넬은 **`MeshPhysicalMaterial` + `transparent:true, opacity:0.46`** 이고 **`transmission` 키워드 0건** → 추가 패스 없음. 리얼리티를 위해 바꾸는 순간 비용 구조가 바뀐다.

| 실측 3건 `[확인·2차·실측]` | 조건 | 결과 |
|---|---|---|
| three.js **PR #28423** (PoC, **미병합**·2026-10-30 갱신) | 투과 예제 + 큐브 10,000개, 불투명 패스 재렌더 → 렌더타깃 복사로 대체 | `render()` **27~28ms → 15~16ms(−42%)** |
| discourse 46522 (2026-04-13, Bersaelor) | 같은 씬 `MeshPhysicalMaterial` → drei `MeshTransmissionMaterial` | **M1 이상 60fps 유지** · **Windows Ultra 5 135U 60→30fps** · **Raspberry Pi 5 20→2fps** |
| three.js 이슈 #27108 (r154+) | `transmission:0.5` 데스크톱·모바일 | **fps 급락**, 복잡한 실씬에서 **모바일 크래시** 보고(수치 없음) |

- **읽는 법:** **맥·데스크톱에서는 안 보이고 저전력·모바일에서만 터진다.** 우리 쇼룸은 **비로그인·폰 진입**이 기본값(§4.5-4·퍼널) → **맥에서 60fps 냈다는 것은 근거가 아니다.**
- **우리 규칙(F10·F13 불변, 구현 규칙만)** `[설계]`:
  1. **기본은 지금처럼 `transparent` + `opacity`.** `transmission`은 **스모크 패널 1~2개에만** 켠다(전 화면 투과 금지).
  2. 켜기 전·후 **draw call·삼각형 수를 `renderer.info.render`로 1회 계측**해 표로 남긴다(4.5-3의 *"리포트 성공≠화면 성공"* 과 같은 규칙).
  3. 켜려면 **r172 이상으로 올리고 `transmissionResolutionScale` 0.5 → 0.33** 순으로 내리며 **1:1 스크린샷 비교** 후 값을 고정. 올리지 못하면 1번만.
  4. `thickness`·`ior`는 **투과를 켠 재질에만** 둔다(안 켠 재질에 남겨 두면 나중에 켜는 순간 예상 밖 비용).
  5. **버전 업은 H1 아님**(로컬 파일 수정·빌드)이지만 **배포는 H1** — 데모는 **로컬/미리보기까지만**.

### 4.5-8. 엔진 버전은 「최신」이 아니라 「전송 예산」이다 — r187 · WebGL은 유지, 업글은 +19% (2026-11-27 09:00 크롤링)

> **왜 이 절인가:** §4.5-7에서 *"투과를 켜려면 r172 이상으로 올려야 한다"* 고 적었다. 그 "올린다"가 **얼마인지**를 이번에 쟀다. 결론은 **지금 올리지 않는다**이고, 올릴 때의 **비용·함정 4개**를 숫자로 남긴다. **F10~F13·F11·티어·단가 무변경.**

- **현재 최신은 r187(0.187.0) — 2026-10-30 발표** `[확인·공식]`: GitHub 릴리스 API 기준 **r187 2026-10-30T08:03Z · r186 2026-09-24 · r185 2026-07-01**. (2차 블로그 일부는 "r186 9월 8일"로 적지만 **태그 공개일은 9-24**다 — 날짜가 갈리면 **GitHub 릴리스**를 쓴다.)
- **WebGL은 죽지 않았지만 "새 기능은 안 늘어난다"** `[확인·공식]`: 공식 매뉴얼 *"WebGLRenderer is still maintained and the recommended choice for pure WebGL 2 applications. However... **there are no plans to add larger new features** to the renderer since the project's focus is now on WebGPURenderer"*, 그리고 *"we are currently investigating the possibility to add **limited node material support** to WebGLRenderer"*.
- **WebGPU는 아직 실험 단계다 — 납품물에 쓰지 않는다** `[확인·공식]`: 같은 매뉴얼이 *"The renderer itself is still in an **experimental state**"* 라고 적는다. 구조는 매력적이다 — **WebGPU 백엔드 + WebGL 2 자동 폴백**(`forceWebGL: true`로 강제 가능), `three/webgpu`·`three/tsl` import, **비동기 초기화**(`setAnimationLoop()` 또는 `await renderer.init()`). 다만 전환하면 `ShaderMaterial`·`onBeforeCompile()`·`EffectComposer`가 **동작하지 않아** 노드 머티리얼·TSL로 다시 써야 한다 → **우리 단일 HTML 데모에는 해당 없음(현재 커스텀 셰이더 0)** 이지만, **고객 납품물의 기본 렌더러로 선택할 근거는 아직 없다**.
- **함정 1 — `three.min.js`가 사라졌다** `[확인·실측]`: jsDelivr에서 `build/three.min.js`를 직접 조회하면 **0.185.0·0.186.0·0.187.0 모두 404**, **0.158.0은 200**(651,651 B). 우리 데모는 `<script src=".../three@0.158.0/build/three.min.js">` 한 줄이라 **버전 숫자만 올리면 즉시 깨진다**. r187에 있는 것은 `three.module.js`(658,900 B)·`three.core.js`(1,474,799 B)·**`three.module.min.js`·`three.core.min.js`**와 `three.webgpu.js`·`three.tsl.js`다.
- **함정 2 — minified 모듈은 비압축 core를 끌고 온다** `[확인·코드]`: `three.module.min.js` 첫 줄이 `import{...}from"./three.core.js"` — **상대 경로 그대로**다. 그래서 `three.module.min.js`만 import하면 **1.47MB core.js**를 받는다. 줄이려면 import map에서 **URL 키로 `.../three.core.js` → `.../three.core.min.js`** 를 매핑해야 한다(베어 스펙디파이어 매핑만으로는 안 된다).

**전송 실측 — 같은 기능을 "지금" vs "r187"로 받을 때** `[확인·실측·CDN]` (curl, jsDelivr, `Accept-Encoding: gzip`)

| 구성 | 원본 바이트 | gzip 바이트 | 현재 대비 |
|---|---|---|---|
| **현행** `three@0.158.0/build/three.min.js` | 651,651 | **162,725** | 기준 |
| r187 **정석** `three.module.min.js` + `three.core.min.js`(import map 리맵) | 392,177 + 422,062 = 814,239 | 89,497 + 105,507 = **194,004** | **+31,279 (+19.2%)** |
| r187 **나이브** `three.module.min.js`만(내부 import가 core.js) | 392,177 + 1,474,799 = 1,866,976 | 89,497 + 290,344 = **379,802** | **2.33배** |
| r187 비압축 모듈 쌍 `three.module.js` + `three.core.js` | 658,900 + 1,474,799 | 129,558 + 290,344 = **419,902** | 2.58배 |

- **읽는 법 ⑴**: 최신으로 올리는 값은 **"+19%"가 맞고, 함정을 밟으면 2.3배**다. 우리 데모 HTML은 **68,246 B·gzip 21,046 B**이므로 **gzip 초기 전송 183,771 B 중 three가 162,725 B = 88.5%**다 — **+31KB는 HTML보다 큰 증가**다. 초기 페이로드 예산(§4.5-4 "2MB 안팎")에는 들어오지만, **폰 3G 체감에서는 늘어나는 쪽**이다.
- **읽는 법 ⑵ — 투과 노브는 살아 있다** `[확인·코드]`: r187 `three.core.js`에는 `transmissionResolutionScale`이 **없고**, `three.module.js`에 **`transmissionResolutionScale = 1.0`** 으로 남아 있다(r172도 동일). 즉 **업글해도 §4.5-7의 노브 규칙은 유효**하다.

**업글하면 화면이 바뀐다 — 마이그레이션 가이드에서 우리 데모에 걸리는 것** `[확인·공식]`

| 버전 | 변경 | 우리 데모 영향 |
|---|---|---|
| r183 | `Clock` deprecated → **`Timer`**, `PostProcessing` → **`RenderPipeline`** | 우리는 **`new THREE.Clock()`을 쓴다**(타임라인 애니메이션) → **포팅 필요**. `EffectComposer`는 없음 |
| r185 | **WebGPURenderer 프리멀티플라이드 알파** 구현 변경 | WebGPU로 갈 때만. **지금은 무관** |
| r186 | **`PCFSoftShadowMap` 제거(WebGPURenderer 한정)**, `PCFShadowMap`이 이제 soft · `Source` → **`TextureSource`** · `Object3D.dispose()` 도입 | 우리는 **`shadowMap.enabled = true` + `THREE.PCFSoftShadowMap`을 쓴다**. r187 WebGL에서는 **상수 생존(`PCFSoftShadowMap = 2` 확인)** — 단 **WebGPU로 가면 `PCFShadowMap`으로 교체 필요**. `Source` 직접 참조 0건 |
| r187 | PMREM이 **cube render target** 기반으로 재작성 · `CubeUVReflectionMapping` 제거 · `MeshPhysicalMaterial` **EON 러프 디퓨즈 BRDF** · `iridescenceThicknessRange` → min/max | **우리 데모가 정확히 PMREM을 쓴다** — 절차적 equirect → `PMREMGenerator.fromEquirectangular()` → `scene.environment`, `envMapIntensity` 4종. **금속(metalness 0.96) 표현이 바뀐다** → 전/후 스크린샷 **필수** |
| r188(예고) | **`LightProbe` deprecated(조명 기여 중단)** · `AmbientLight`/`HemisphereLight`가 Standard/Physical에 **스페큘러도 더함** · **멀티바운스 AO**로 오클루전 약화 · `iblIrradiance` 제거 | 우리는 **`HemisphereLight`를 켜고 환경맵도 쓴다** → 공식 가이드대로 **fill의 `intensity`(현재 0.7)를 내려야 할 수 있음**. `LightProbe`·AO 미사용 |

- **우리 규칙(구현 규칙만, 결정 번호 없음)** `[설계]`:
  1. **v1.1은 r158 그대로 둔다.** 업글은 **별건 1회**로 하고, 그 회차에 **전송·스크린샷·프레임 3종 세트**를 함께 낸다(하나만 하면 §4.5-3의 *"리포트 성공≠화면 성공"* 재현).
  2. 올릴 때는 **버전을 정확히 고정**(`three@0.187.0`)하고 **import map + `three.core.js` URL 리맵**을 쓴다. `three.min.js` 경로를 찾지 않는다(없다).
  3. **WebGPURenderer는 고객 납품물 기본값으로 쓰지 않는다** — 공식이 *experimental* 이라고 적은 동안은 `forceWebGL` 테스트 대상일 뿐이다.
  4. 업글 검수 항목: ⑴ gzip 전송(현행 162,725 B 기준) ⑵ 재질 4프리셋 전/후 캡처 ⑶ 분해·프리셋 12조합 NaN 0 ⑷ 폰 1대 프레임. **배포는 H1**(지금은 로컬/미리보기).

### 4.5-9. r187의 PMREM 재작성 — 「금속이 바뀐다」의 실체와 대가 (2026-11-28 09:00 크롤링)

> **근거:** three.js PR **#34585** "PMREMGenerator: Replace the CubeUV atlas with cube render targets" — **merged 2026-09-18**, merge commit `2f804021…`, +1,375/−1,999, 111 files **1차 문서 직접 열람** `[확인·공식]`.

| 항목 | 공식 측정값 | 우리 데모에 미치는 것 |
|---|---|---|
| **색 정확도** | Blender Cycles 대비 평균 RGB 오차 **37~82% 감소**(Royal Esplanade·Pisa·Spot1Lux·Venice Sunset 구 그리드·ACES 톤매핑) | 금속(0.96)·반사 프리셋의 **인상이 확실히 바뀐다** → 전/후 캡처 없이 납품 금지 |
| **렌더 시간** | 30구·1080p **M1**: WebGL **3.14→2.36ms(−25%)** · WebGPU **2.68→2.26ms(−16%)** · WebGPU→WebGL 폴백 **3.48→3.38ms(−3%)** | 폰에서는 **이득이 작다**(폴백 경로). 데스크톱 WebGL에서만 의미 |
| **PMREM 생성** | 1K HDRI **9.85→10.38ms(느려짐)** · 2K **25.12→20.03ms(빨라짐)** · WebGPU 1K **9.54→12.99ms** | 우리는 **절차적 equirect를 로드 때 1회** 생성 → **1K로 만들면 오히려 느려진다**. 생성물 캐시·해상도 선택이 더 중요해진다 |
| **메모리·다운로드** | 사전 필터 KTX2 환경맵 512px면 **3MiB→2MiB(약 −33%)** · 총 파일 **15.09→14.10MB(−6.6%)** | 환경맵을 **KTX2로 납품**하면 §4.5-6과 합쳐 GPU 메모리 예산이 실제로 줄어든다 |
| **번들** | WebGL 코어 gzip **88.92→87.30kB**(−1.62kB) | §4.5-8 전송 예산표에 영향 없음 |

- **공짜가 아니다 — 필터링 퇴보 보고 `[확인·공식·코멘트]`:** 메인테이너 Mugen87이 macMini·iPad·안드로이드 2대·태블릿·Quest 2·윈도우 노트북에서 회귀 없음을 확인하면서 *"새 PMREM은 **텍스처 필터링이 이전보다 약간 나쁘다**(1080p 노트북에서 더 잘 보인다)"* 고 적었다. → **거친 면 반사·저해상도 화면에서 확인 항목**.
- **→ 업글 회차 검수에 2줄 추가 `[설계]`:** ⑴ 재질 4프리셋 캡처를 **1080p 노트북 1대**에서도 본다(휘도·필터링) ⑵ 환경맵 생성 시간을 **1K/2K 둘 다** 재고, 1K가 느려지면 **생성물 캐시**로 회피. **v1.1 r158 유지 결정 불변.**

## 4.6 컨피규레이터 UX — 다섯 개의 결정 (2026-11-28 09:00 크롤링)

> **근거:** Vitra 플래그십 컨피규레이터 리디자인(디자이너 Jonas Auernhammer, 2026-10-24) `[확인·열람]` · Hilo Studio 의자 컨피규레이터(2026-10-15) `[확인·열람]` · Simplio3D Zdesk 사례(2026-10-19) `[확인·2차·벤더]` · Design Within Reach 디지털 쇼룸(Vendry 수록, 2026-11-10) `[확인·2차·벤더]`.

| 결정 | 두 갈래 | 우리 쪽 선택 기준 `[설계]` |
|---|---|---|
| **① 단계 vs 서브레이어** | Vitra는 **단계별을 버리고 서브레이어**를 택했다(*"step-by-step은 조합 시도가 너무 오래 걸린다"*). Hilo는 **한 화면 한 결정**을 택했다(카메라가 해당 부품으로 이동) | **비교가 핵심이면 서브레이어**(패널·색·치수 조합 시험) · **처음 보는 사람·의존이 강한 옵션이면 단계별**. 우리 1호는 **옵션 4개(F10)** 라 **서브레이어 + 우측 패널**이 맞다 |
| **② 선택 전에 보여준다** | Vitra 이전 버전의 최대 불만: *"각 옵션을 적용한 뒤에야 어떻게 보이는지 알 수 있었다"* → 썸네일 자동 생성 파이프라인 | 우리 아크릴 색 4종·프리셋 12조합은 **적용 전 썸네일** 필수(없으면 사용자는 한 조합만 보고 이탈) |
| **③ 빈 화면을 주지 않는다** | Hilo·Vitra 모두 **프리셋/추천 구성**을 시작점으로 | 우리 12조합 중 **3개를 "추천"**으로 노출(0원 작업) |
| **④ 값 옆에 리드타임** | Vitra: 고객이 **배송 시간을 중시**한다는 걸 이전 데이터로 알고 **가격 옆에 배치**, 선택이 리드타임을 바꾸면 표시(DWR도 같다) | 우리 1호는 **서랍·도어 수·색이 제작 기간을 바꾼다** → 가격 옆 **"제작 ○일"**을 같이 계산. **F13 PDF에도 같은 숫자** |
| **⑤ 끝은 폼이 아니라 물건** | Hilo: 마지막에 **일련번호·이름표**("designed by you") + **IKEA 효과**로 내 것 느낌 → "설정 보내기"가 리드가 된다 · AR은 서버가 그 자리에서 **glTF(Android)+USDZ(iPhone)** 생성 | 우리는 `Configuration ID`(§3)와 **같은 결** → **이름·번호를 붙이는 것만으로 전환 동기가 생긴다**. AR은 **결정 사항(F13 밖)** |

- **접근성·휘발성 주의 `[설계]`:** Vitra 사례에서 **모바일 3D 공간이 좁아** 선택지가 가려지는 문제가 명시됐다 → 우리 모바일 뷰 스펙([[M-gov-modular-furniture]] 「모바일 뷰어」)에서 **옵션 패널이 캔버스를 덮지 않는지**를 검수 항목으로 넣는다.
- **하지 않는 것:** 이 UX 규칙을 **결정 번호(F10~F13) 변경**으로 해석하지 않는다. 옵션 범위·가격·티어는 그대로다.

## 5. 우리 적용 — 스펙에 붙는 자리 (결정 번호 신규 없음)

| 우리 자리 | 이번에 고정된 것 | 태그 |
|---|---|---|
| **F10** 커스터마이저 옵션(치수·단수·서랍/도어 수·아크릴 색) | 넷 전부 **규칙 기반 재계산 대상** — 모델링 추가 없이 구현 가능(옵션 범위 자체는 불변) | `[설계]` |
| **F13** 내보내기(PDF → QR → JSON) | 순서 유지. **PDF 라벨은 캡션 값으로**(HTML 오버레이 금지) | `[설계]` |
| 1호 쇼룸 v1.1 | 추가 4개 — **규칙 위반 사유 문장 · `Configuration ID` · Split-screen 비교 · LCP/전송량 측정** | `[설계]` |
| BOM·재단 | `bom.json` + 재단 CSV가 **ERP 자리**(사지 않고 파일로) | `[설계]` |
| 렌더 검수 | Visual QA 서브에이전트 → 사람이 회차당 1건 | `[설계]` |

- **하지 않는 것** — 오픈소스 빌더 SaaS를 우리 상품으로 재판매, **IKEA 상표·카탈로그 사용**(F16 주의 유지), 외부 이미지·텍스처 무단 사용, 벤더 전환율 수치 인용.

## 6. 미확인
1. **Piedra의 6MB·LCP 2.0초는 그 프로젝트 조건**이다 — 우리 모델·텍스처에서 재측정 전 **인용 금지**.
2. Modelwright·3dconfigurator.dev·Ink & Algorithm은 **에이전시/벤더 블로그**다. 전환 개선 주장은 [[R-3d-showroom-benchmarks-20261122]] 기준대로 `[벤더 인용]`으로만.
3. `@rewind02` 워크플로의 **실제 결과물 품질** — 글·이미지 기준이고 우리 렌더에서 미검증.
4. **국내 관공서 견적 양식**(품명·규격·수량·단가·금액)과 우리 PDF 필드 대조 — 아직 안 했다.
5. 2020 프로파일 + 합성목재 규칙으로 **어떤 조합이 실제로 제작 가능한지**(절단·조립 한계·최소 반폭) — 1호 샘플 실측 전 미확정.
6. **AR 룸 플레이스먼트** — 세 사례 모두 "있으면 좋다" 수준. 우리 납품 범위에 넣을지 유진 님 결정 사항.
7. **압축 후 실측이 우리 모델에서 나온 값인지**(§4.5) — 3d-asset.com·smirnov-artur 수치는 **남의 모델**이다. 우리 1호 GLB에서 재측정 전 **"855KB" 같은 수치 인용 금지**.
8. **Brotli 사전 압축을 정적 호스팅에 실제로 거는 방법**(`.br` 파일 + `Content-Encoding` 또는 CDN 설정) — 우리 호스팅 선택(F11) 전이면 미확인. → **2026-11-26 부분 확인(§4.5-5):** Cloudflare Pages는 **`model/gltf-binary`를 기본 압축 목록에 두지 않아** `.glb`가 그대로 나간다(공식 목록 + 실측 3건). 방법은 **빌드 `.br`/`.gz` + Worker·Function `Content-Encoding`** 또는 호스트 교체. **`_headers`만으로는 불가.** 다만 **F11(호스팅) 미결**이라 우리 도메인에서의 실측은 아직 없다.
9. **Meshopt 노멀 8bit가 우리 스모크 아크릴·유리 재질을 깨는지** — 문서상 위험만 확인. **렌더 비교 1회 전에는 확정 금지.**
10. **KTX2를 우리 모델에 넣었을 때의 실제 전송·GPU 수치**(§4.5-6) — Khronos 예제는 **남의 자산**이다. 우리 GLB에 텍스처가 생기기 전에는 **"22%"를 우리 성능으로 인용 금지**.
11. **우리 폰(중급 안드로이드)에서 `transmission`의 실제 fps** — §4.5-7의 실측(M1·Ultra 5 135U·RPi5)은 **전부 남의 기기**다. 우리 데모에 투과를 켜고 **실기 1대**로 재기 전에는 "모바일에서 괜찮다"고 말하지 않는다.
12. **r172 이상으로 올렸을 때 기존 데모의 렌더 차이** — three.js는 마이너 버전에서 재질·라이트 기본값이 변한다(r154 투과 성능 저하 사례). **업글은 전/후 스크린샷 비교 세트와 함께**만.
13. **`transmissionResolutionScale` 0.33의 화면 열화 정도** — PR 설명은 *"minimal visual degradation"* 이상 말하지 않는다. 우리 스모크 그라디언트에서 **보이는지 안 보이는지**는 우리가 봐야 한다.
14. **업글 전/후 우리 폰 프레임** — §4.5-8의 전송 수치는 쟀지만 **프레임은 안 쟀다**. r158→r187에서 빨라지는지 느려지는지는 **실기 1대 측정 전 말하지 않는다**.
15. **r188 정식 릴리스 시점·최종 변경 목록** — 마이그레이션 가이드의 `187 → 188` 절은 **예고**다. 릴리스 후 바뀔 수 있으므로 그때 다시 읽는다.
16. **우리 데모의 `Clock`·`Source`·그림자 사용 여부** — 이번에 grep으로 확인: **`Clock` 사용 · `PCFSoftShadowMap` 사용 · `Source` 0건**. v1.1에서 더 쓰면 업글 회차에 다시 본다.
17. **r187 PMREM의 필터링 퇴보가 우리 장면에서 보이는지**(§4.5-9) — 메인테이너가 *"약간 나쁘다·1080p에서 더 보인다"* 고만 적었다. **우리 금속·스모크 장면에서 재현 전에는 인용도, 무시도 금지.**
18. **컨피규레이터 UX 5결정의 전환 효과 크기**(§4.6) — Vitra·Hilo는 **사례 글**이고 A/B 수치가 없다. DWR의 *"+300%"* 는 **벤더 사례 페이지 값**이다 → **우리 고객에게 기대치로 약속 금지.**
19. **일본·한국어 UI에서 서브레이어 방식의 실제 사용성** — 사례 3건 모두 영어·유럽어 UI. 한글 라벨 길이(패널 폭) 검증 없음.

## 7. 파생

- [[M-gov-modular-furniture]] 「3D 커스터마이저」 **§5 구현 아키텍처** 신설 — 규칙 기반 재계산·사유 문장·`Configuration ID`·PDF 캡션
- [[R-3d-showroom-benchmarks-20261122]] — **전환(벤치마크) ↔ 구현(이 노트)** 짝
- [[M-3d-minitool]] 후보 4 — 같은 셋업으로 미니툴 제작(툴 매출 0)
- [[M-agent-loop-graph]] N4 — Visual QA 루프는 검증 노드의 이미지판
- `tasks/inbox/TASK-20261122-001.md`(쇼룸 v1.1) — 위 추가 4개 항목의 실행 자리, **새 태스크 발급 없음**
- **§4.5-5 호스팅 압축 계측** → [[M-gov-modular-furniture]] 「3D 커스터마이저」 §5 배포 1줄 · **F11 비교표 3문항**(새 결정 번호 없음)
- **§4.5-6 KTX2** → 같은 절 · 텍스처 도입 시점의 선택 규칙(단일 모델은 WebP 먼저)
- **§4.5-7 투과 비용** → [[M-gov-modular-furniture]] 「3D 커스터마이저」 §5에 **투과 스위치 3줄** · `three@0.158.0` 데모에 **노브가 없다**는 사실 고정(업글은 별건)
- **§4.5-7 버전 경계** → `TASK-20261122-001`(쇼룸 v1.1)에 **새 태스크 발급 없음** · 재질 검수 항목에 "투과 전/후 draw call 표" 1줄
- **§4.5-8 엔진 버전 예산** → [[M-gov-modular-furniture]] 「3D 커스터마이저」 §5에 **전송 예산 1줄**(three 번들 포함) · `TASK-20261122-001` **v1.1 추가 절**에 업글 검수 4항목(새 태스크 없음) · **r158 유지**
- **§4.5-9 r187 PMREM** → `TASK-20261122-001` 업글 회차 검수에 **2줄 추가**(1080p 노트북 캡처·1K/2K 생성 시간) · [[M-gov-modular-furniture]] §5에 1줄. **버전 결정 불변**
- **§4.6 컨피규레이터 UX 5결정** → [[M-gov-modular-furniture]] 「3D 커스터마이저」에 **「선택 전 썸네일·프리셋 3개·리드타임 병기」 3줄** · **F10~F13 범위·가격 불변**
