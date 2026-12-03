---
type: raw
status: raw
source: "2026-12-03 오후 유진 님 대화·조사 및 X 마이너 Skill 파이프라인 세팅"
module: M-3d-minitool
tags: [raw, x-marketing, agent-skills, omnicad, celadon-keycap, china-tech, amazon-ergo]
created: 2026-12-03
---

# 2026-12-03 오후 — 마이너 AI Skill X 운영 전략 · 청자 투각 키캡 · 중국 씬 · Ergo 클러스터 견적

## 1. `@CommunismHaruh1` (GitHub `Haruhi764`) X 운영 & `OmniCAD-Skill` 분석

- **계정 실체**: 중국 쓰촨 08년생 대학생 개발자. X 개설 16일 차에 팔로워 4.6K, 일 최대 노출 31.1만(수익화 유효노출 22.8%) 달성.
- **트래픽·수익화 구조**:
  1. GitHub의 스타 6~11개짜리 이공계·연구용 마이너 Skill(GraphPad Prism, XRD/XPS, 병리 슬라이드 등)을 매일 발굴해 실무자·연구생 트래픽 흡수.
  2. 본인 오픈소스 `OmniCAD-Skill`(★349, MIT)과 `OmniSolidWorks-Skill`(★113)을 고정 트윗으로 띄워 프로필의 AI 소점·QQ 커뮤니티로 유입.
- **`OmniCAD-Skill v1.3.0` 구조**: `intake → build(Python DXF) → oqa(치수 충돌·단위 검수) → publish(Windows AutoCAD COM)`. 치수·파라미터를 명확히 넘겨야 동작하며, DWG/PDF 네이티브 출판은 Windows 정식 AutoCAD(2023 실측) 기준(macOS 미지원).

## 2. X(트위터) 마이너 AI Skill 소개 파이프라인 세팅

- **일일 자동화 등록**: 매일 오전 10:00 GitHub에서 스타 5~150개 미만 최신 AI Skill 2개를 발굴해 한국어 X 포스트 초안(본문 + 타래 설치법) 생성 (`scheduled-actions/🔍-깃허브-마이너-skill-x-초안-발굴`, 중복 방지 `notes.md` 연동).
- **1차 샘플 2편 확보**:
  - `aaldrich29/gridfinity-workshop` (★9): 공구 사진 촬영 → ArUco 마커 기준 1mm 실측 · 3D 프린터용 OpenSCAD/STL 수납함 설계 Skill.
  - `AayushPandey2/notes-skill` (★8): PDF·논문·자막 → 이론·실습·치트시트 3종 옵시디언 학습 노트 생성 Skill.

## 3. 룽취안 청자 투각 키캡 아이디어 & 샤오홍슈 구조

- **소재**: 룽취안(용천) 청자 투각(영롱자기) 찻잔 — ¥194 (2026-12-03 환율 198원 기준 약 38,400원).
- **플랫폼 차이**: 인스타는 무드·외부 링크 이탈 구조인 반면, 샤오홍슈는 공예 디테일·빛 투과 영상 등 물건 자체의 서사(种草)로 피드 내 즉시 결제 전환.
- **키보드 시장 공백**: 단색 청자 세라믹 키캡(Cerakey)이나 염료승화 PBT는 존재하나, **투각 문양 사이로 백라이트 LED가 투과되는 영롱자기 스타일 키캡은 미출시 상태** (커스텀 키보드 포인트 아티산 키캡 유망).

## 4. 2026-12-03 중국 테크 씬 & Amazon Ergo 1.1T 로컬 견적

- **중국 테크 동향**: Antigravity 12/2 서드파티 개방 지연(단 정지 시 본계정 연좌제 해제 약관 완화). DeepSeek × 화웨이 승腾(Ascend) `DeepInfer` 공개로 중국 모델 주간 호출량 미국 대비 11.9배(V4.1 Flash 주 100조 토큰) 달성.
- **Amazon Ergo (1.1T-A55B) 로컬 클러스터 비용**:
  - 공식 최소 `MXFP4 (4-bit)` = **626GB** → 512GB 1대 불가, **512GB + 256GB 맥 스튜디오 2대(총 768GB)** 썬더볼트 5 RDMA 클러스터 필요 (12/2 M5 Ultra 512+256GB 실측 30 tok/s).
  - 최신 M5 Ultra(512+256GB) 약 **2,100만~2,700만 원대** / 중고 M3 Ultra(512GB 단종 프리미엄) 조합 시 **3,000만 원 이상** / 3비트 양자화(`Ergo-TFQ-Balanced`, 426.4 GiB) 시 512GB 1대 구동 가능.
