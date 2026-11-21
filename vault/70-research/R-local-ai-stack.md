---
type: research
status: active
module: M-unmanned-ai
tags: [research, local-ai, apple-silicon, ane, inkling, anemll, vibevoice, subscription, hardware]
source: Thinking Machines `Inkling 2 Mini` 발표 스레드 · `@anemll` 스레드 1~7 · `VibeVoice` 저장소 · 2026-11-21 대화
created: 2026-11-21
---

# R-local-ai-stack — 로컬 AI 3카드: 지금 무엇이 어디까지 돌아가나

## 한 줄
**메인 두뇌는 구독, 로컬은 보험.** 오늘 새로 확인한 `Inkling 2 Mini`(26.4B·16GB 구동)와 `Anemll-Forge`(ANE+GPU 병렬·700 tok/s)는 "로컬이 쓸모없다"를 뒤집지 않고, 로컬의 자리를 **무검열·무제한 단순 노동·보험**으로 좁힌다.

## 1. `Inkling 2 Mini` (Thinking Machines, 2026-11-21)
| 항목 | 값 |
|---|---|
| 라이선스·크기 | **Apache 2.0**, **26.4B** |
| 구조 | 중간 12개 레이어를 3번 반복하는 **Looped Transformer** (MoE 여부는 `[미확인]`) |
| 성능 | AA Index **20.1**, DeepSWE **48.2%** |
| 구동 | Ollama로 **32GB 맥**, Unsloth Dynamic GGUF(`llama.cpp`)로 **16GB 노트북** `[확인]` |
| 실측 속도 | M5 Max 48GB **125 tok/s**, M5 Ultra 스튜디오 **210 tok/s**(Sonnet 5.5의 1.8배) `[벤치마크]` |

## 2. `Anemll-Forge` (`@anemll`)
| 항목 | 값 |
|---|---|
| 핵심 | **FFN 전부 → ANE**, **어텐션 + DeltaNet 믹서(FP8) → GPU** 동시 |
| 디코드 | 64K까지 ANE 전담, 그 이상 GPU 보조 + 온칩 스크래치패드 |
| 실측(M6 + Qwen 3.8 27B) | 프리필 **최대 +40% → 700 tok/s 돌파**, 생성 에너지 **41~50%↓**, 입력 15~24%↓ |
| 버전 표기 | 브리프의 `V8.2`는 원문 스레드에 없음 `[미확인]` |

## 3. `VibeVoice` (Microsoft)
- **60분 음성 한 번에 인식 + 화자 분리 + 300ms 실시간 응답**, **GPU 없이 CPU만으로 동작** `[확인]`.
- 90분 음성 **생성** 코드는 악용 문제로 공식 저장소에서 내려감 → **인식·대화용**.
- 쓰임: 교육원 회의록 0원 / 브이로그 자막·컷 / 시니어 안부 음성 챗봇 엔진.

## 4. 구독 vs 로컬 — 숫자
| 항목 | 값 |
|---|---|
| 클로드 맥스 $100 | Opus 5.5 기준 **46.4배**(월 $4,640어치) `[벤치마크]` |
| 구글 AI Ultra 5x $99.99 | 모델 한도 5배 + **YouTube Premium 가족(6명)** + Cloud/Gemini **월 $40** + **20TB** + Flow 10,000 |
| 앤트로픽 3분기 | **영업적자 -5.67억 달러**, 서버 약정 9,000억 달러+ `[확인]` |
| 요금 전망 | 가격표 인상보다 **주간 한도·크레딧 분리**로 조임 `[설계]` |
| 장비 | 32GB 150~220만(중고) / 64GB 280~380만 `[벤치마크]` |

**규칙**: ⑴ 클로드 맥스 유지 ⑵ Ultra 5x는 ⓐ 유튜브 가족 ⓑ 20TB ⓒ Gemini 크레딧 중 **둘**이 실제로 필요할 때 ⑶ 로컬은 큰 돈 없이 보조.

## 5. 부수 확인
- **GTA 6**: 2026-11-19 기준 PS5·Xbox Series X|S 전용, PC판·PC 클라우드 스트리밍 없음. 구형 Xbox One 18~24만+구독 / Series S 25~31만 `[벤치마크]`.
- 보안: ARTEX 사건(한국 금융사 피격·복제 서버 1,600+) → 외부 설치 스크립트 금지·키 `.env`·로컬 바인딩.

## 모듈 접합
| 트랙 | 얻는 것 |
|---|---|
| [[M-unmanned-ai]] | 매장 로컬 `gemma4`+LoRA 자리에 **Inkling 2 Mini**(26B급) 대체 검토 — 유지비 0원 논리 강화 |
| [[M-b2b-reels]] | VibeVoice로 자막·컷 자동화, 렌더 서버 부하 감소 |
| [[M-keyboard-desk]] | 로컬 모델을 돌리는 데스크(AI 워크스테이션) 자체가 콘텐츠·상품 |
| [[O-pricing-2026Q4]] | 무인매장 월 유지비(C-3 29만)의 원가 근거 갱신 |

## 미확인
- Inkling 2 Mini의 MoE 여부, Anemll-Forge 버전, 16GB 노트북 실측 속도.
- 라이선스: Apache 2.0(Inkling) vs AGPL(OpenMontage) 상업 이용 경계는 내부 도구/납품 구분 필요.

## 파생
- [[R-20261121-master-synthesis]] — 오늘 전체 지도
- `docs/2026-11-21-namuwiki-obsidian-encyclopedia.md` 6장
