# agent_loop — 루프 회차 기록과 게이트

이 폴더는 **실행 그래프의 한 회차(run)를 기록하고, Stop/Verify 기준으로 판정**하는 자리다.
정본 스펙은 `vault/10-modules/M-agent-loop-graph.md`, 그래프 정의는 `graph.json`.

```
graph.json                  노드 5개 · 엣지 7개 · Stop(H1~H4) · Verify(V0~V5)
runs/<날짜>-<슬러그>.json     회차 1건의 기록 (아래 스키마)
tests/test_gate_check.py    도구 자체 시험 (14개)
```

## 명령 2줄

```
python3 scripts/gate_check.py data/agent_loop/runs/<run>.json
python3 -m unittest discover -s data/agent_loop/tests -p "test_*.py"
```

`gate_check.py`는 **아무것도 실행하지 않는다.** 기록에 적힌 값과 파일 실물(존재·sha256·본문)만 본다.
예외는 `V4` 하나 — `scripts/vault_index.py --strict`를 직접 돌려 exit 0인지 확인한다(`--no-vault`로 생략 가능).

## 판정과 종료 코드

| 결정 | 종료 코드 | 뜻 |
|---|---|---|
| `PROCEED` | **0** | 대기열로 넘긴다(verdict `pass` 또는 `warn`) |
| `HOLD` | **3** | H1·H2·H4에 걸림 — **유진 님 결재·한도 결정 전에는 진행 금지** |
| `BLOCK` | **4** | 검증 실패 또는 H3 — 이 산출물은 대기열에 올리지 않는다 |

판정 어휘는 `data/assembly_factory/factory/qa/common.py`와 같다.
`pass` / `warn` / `block` / `not_checked` 이고, **측정하지 않은 규칙이 하나라도 있으면 pass가 될 수 없다.**

## 회차 기록 스키마

```json
{
  "run": "2026-11-23-bridge-loop-spec",
  "loop": "bridge-evolution",
  "node": "verify",
  "nodes_done": ["ingest", "classify", "build"],
  "actions":       [{"type": "file_write", "detail": "...", "approved_by_user": true}],
  "commands":      [{"cmd": "python3 scripts/vault_index.py --strict", "exit": 0}],
  "artifacts":     [{"path": "vault/10-modules/M-agent-loop-graph.md", "sha256": "<64hex>"}],
  "numbers_paths": ["vault/10-modules/M-agent-loop-graph.md"],
  "phrase_paths":  ["vault/10-modules/M-agent-loop-graph.md"],
  "verifier":      {"blocks_consecutive": 0, "block_ids": []},
  "gates":         {"f1_gyeopup": "confirmed"},
  "budget":        {"krw_used": 0, "krw_limit": 0, "api_calls": 0, "api_limit": 0}
}
```
`gates.f1_gyeopup`는 **해당 없음(유진님 확인 2026-12-06)** 이후 기본값 `confirmed`. 생략해도 `gate_check.py`가 confirmed로 본다. 과거 회차의 명시적 `unconfirmed`만 레거시 HOLD다.


- `actions[].type` — 외부·돈 계열은 `graph.json`의 `stop.H1.types`, 등록·판매 계열은 `H2.types`에 있다.
  결재를 받은 동작만 `"approved_by_user": true`를 단다. **적지 않으면 결재 없는 것으로 본다.**
- `artifacts[].sha256` — 검증 시점의 해시. 이후 파일이 바뀌면 `V2` block(검증 뒤 수정 금지).
  해시를 비우면 `V2` warn(불변 증명 없음).
- `numbers_paths` — 수치 태그를 볼 문서. 비우면 `.md` 산출물 전체.
- `budget` — 한도가 0인데 사용이 0보다 크면 H4(0원 한도 초과).

## 회차를 남기는 규칙

1. 회차는 **노드가 끝날 때마다** 남기지 않는다. **verify에 도착했을 때 1건** 남긴다(그 전에는 로그·커밋으로 충분).
2. 기록 없이 "완료"라고 보고하지 않는다 — 이 도구를 돌린 출력이 완료 보고의 근거다.
3. `BLOCK`이 나면 같은 회차를 고쳐 다시 돌린다(1회까지). 2회 연속이면 H3로 라인 정지.
4. `HOLD`는 실패가 아니다. **멈춘 이유 1줄**을 기록에 남기고 유진 님 결재 카드로 올린다(하루 3건 상한).
