---
type: raw
status: promoted
promoted_to: R-embeddinggemma-biomed-20261218
promoted_at: 2026-12-18
topic: embeddinggemma-biomed
source: https://www.threads.com/share/GWiyKTOnY (Threads `@choi.openai` · 글 `DhDvL2_D5Ev` · 유진 님 2026-12-18 07:30 KST 수신 · 본문만 열람, 스레드 후속 글은 로그인 필요) + 1차 출처 대조 — Google blog «Introducing EmbeddingGemma for Biomedicine»(2026-12-17 17:00 UTC = 12-18 02:00 KST) · Hugging Face `google/embeddinggemma-biomed` 모델카드 · `litert-community/embeddinggemma-biomed-740m-litert-lm` 모델카드 · HAI-DEF Terms of Use(2024-11-15) · HAI-DEF Prohibited Use Policy(2024-11-14) — 2026-12-18 09:0x KST 열람
promote_to: R-embeddinggemma-biomed-20261218
module: local-ai
created: 2026-12-18
tags: [raw, embedding, biomedical, google-deepmind, gemma, on-device, offline, privacy, hai-def, b2b, 20261218]
---

# 2026-12-18 — 구글 `EmbeddingGemma for Biomedicine` «인터넷 없이 병원 서버·폰에서 도는 의료 임베딩» — bridge 반영 요청 (유진 님 «오늘 내가 준 링크들 사업에 적용해»)

## 원문 취지 (정제 전 · 요약)

- 유진 님이 **2026-12-18 07:30 KST** Threads 링크를 보냈다. 본문(작성자 `@choi.openai`, «6h» 전 게시)은:
  > 🚨 속보) 구글 딥마인드가 엑스레이, 피부 사진, 병리 슬라이드, 진료 기록, 단일세포 데이터를 한 번에 검색하는 의료 임베딩 모델을 오픈 모델로 공개했습니다. 인터넷 없이 병원 서버나 휴대폰에서 돌아가고, 우간다의 Crane AI Labs는 이미 이 모델로 오프라인 의료 검색 도구를 만들었는데요. EmbeddingGemma for Biomedicine이 병원 검색을 어떻게 바꾸는지 정리했습니다 🧵
- **스레드 후속 글은 열지 못했다**(Threads는 후속 글·댓글에 로그인 필요) `[미확인]` → 판단 근거는 **1차 출처(구글 블로그·모델카드·약관)** 다.

## 확인한 사실 (1차 출처 · 같은 날)

- **공개:** 2026-12-17 블로그 게시(17:00 UTC = **12-18 02:00 KST**) · HAI-DEF 소속 · **가중치는 HAI-DEF Terms of Use, 코드만 Apache 2.0** `[확인·1차·공식]`.
- **구조:** 텍스트 **270M**(가중치 약 **550MB**) · 텍스트+이미지 **440M**(약 **880MB**) · 통합 체크포인트 **740M**(오디오 300M은 의료 적응 없음) · **768차원** · MRL로 **512d·256d**(인덱스 저장 최대 **3배** 절감) · **8,192 토큰** 문맥(MedSigLIP 64토큰의 **128배**) · LiteRT-LM 압축판 **200MB 미만** `[확인·1차·공식·모델카드]`.
- **도구:** Transformers · Sentence Transformers · LiteRT-LM · vLLM · SGLang · MLX · llama.cpp · Ollama · GGUF 배포본 존재 `[확인·1차·공식]`.
- **성능(자사 벤치):** 주 벤치마크 **32/33** · 이미지·임상 텍스트 **27개 중 26개**에서 MedSigLIP 상회 · 단일세포 선형 프로브 **6/6** · RAG **10개 전부** 개선 · 합성 기록 QA 상위 5건 검색 **95.0%**(전량 상한 **97.4%**) `[확인·1차·공식·자사 벤치]`.
- **금지·제한:** 임상 사용 · 의료기기 «제조자»로 비춰지는 사용 · **권리·복지에 영향을 주는 자동 결정**(healthcare 포함) 금지, 호스팅 서비스 제공도 **Distribution** 으로 조건 부착 `[확인·1차·약관]`.

## 냉정 메모

- **\"오픈 모델\"이라는 말이 라이선스를 뜻하지 않는다** — 가중치는 HAI-DEF 약관이고 임상·자동 결정이 막혀 있다. 모델카드도 *\"does not provide any medical functionality\"* 라고 적는다.
- **벤치는 구글 자사 벤치** — 독립 재현 0건 `[미확인]`. **한국어 문서 검색 품질 측정 0회** `[미측정]`.
- **우리 상품은 «검색 인덱스»지 «진단 보조»가 아니다** — 병원 대상은 개인정보보호법·의료법·의료기기 해당 여부 검토 전 금지 `[미확인]`.

## 판정 메모 (2026-12-18 09:2x · 유진 님 지시 · 같은 세션 승격)

- **판정: 승격** → [[R-embeddinggemma-biomed-20261218]] 신설. **리서치 + 도입 후보 `[설계]`** · **새 모듈·가격·티어·게이트 0건** · 다운로드·설치·계정·결제 **0건** · **0원**.
- **3조건:** ⑴ 실행 가치 — 우리 «프라이빗 로컬 AI 세팅»의 **오프라인 데모** 재료(880MB·출처 인용 검색) ⑵ 근거 — 구글 블로그·모델카드·약관 직접 열람 ⑶ 중복 아님 — [[R-local-ai-stack]]은 **엔진·모델 릴리스 추적**, 이 노트는 **도메인 임베딩 × 폐쇄망 상품 형태**다 `[설계]`.
- **연결:** [[00-raw-inbox]] · [[R-embeddinggemma-biomed-20261218]] · [[R-local-ai-stack]] §53 · [[M-unmanned-ai]] · `BUSINESS_MASTER.md` §4.2
