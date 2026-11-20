# 사람 검수 — 20261120-deck-geo-card-sample

기계 판정: **warn** — block 0 · warn 1 · 측정 안 함 4 · pass 19 (규칙 24개 중 20개 측정)

아래를 전부 `[x]`로 바꾼 뒤 `run.py gate <이 폴더>`를 돌려야 delivered가 true가 된다. block이면 체크해도 false다.

- [ ] H1 제목·수신자·목적이 맞는가 (첫 장만 보고 누구에게 무엇을 파는지 알 수 있는가)
- [ ] H2 수치 2개를 골라 원고(manuscript)와 직접 대조했다
- [ ] H3 글꼴·색·박스 배치가 리포트와 같고, 검사가 통과시킨 것 1건을 직접 확인했다(오탐·누락 1건 확인). not_checked 목록을 읽었다
- [ ] H4 나가면 안 되는 정보(개인정보·미공개 금액·남의 자료·가상 수치)가 없다
- [ ] H5 PDF를 실제로 열어 글자 잘림·폰트 대체가 없는지, 흑백 인쇄에서도 읽히는지 봤다

## 기계가 측정하지 않은 것 (사람이 봐야 한다)
- meta.gaming.5: 편법 5번(자기 비교·기대값 복사)은 정적 탐지 불가 — 변이 테스트 영역(008 5-1절, 미도입)
- meta.gaming.6: 편법 6번(전부 mock)은 정당한 단위 테스트와 기계로 구분 못 함 — 사람 확인
- license.font: 맑은 고딕을 PDF에 넣어 밖으로 보내도 되는지(임베드 배포 조건)는 기계가 판정 못 함 — 확인 전에는 외부 발송 금지
- deck.browser_render: deck.html을 브라우저로 여는 확인은 자동화하지 않음(학교 PC, 브라우저 자동화 안 함) — 사람 게이트 H5

## block·warn
- [warn] deck.orphan — 측정 {"paragraphs": 35, "matched": 35, "multi_line": 3, "orphans": 2}
  - {"where": "slides[0].cards[0].boxes[1].lines[0]", "last_line": "다.", "lines": 2}
  - {"where": "slides[0].cards[2].boxes[1].lines[2]", "last_line": "음)", "lines": 2}
