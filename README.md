# bridge-bot

Bridge Bot — scaffold a shared GitHub workspace so Grok, ChatGPT, Gemini, Claude, and Copilot can hand work off to each other. AGENTS.md, STATE.md, HANDOFF.md, and SETUP.md templates included.

## 📌 처음 읽는 AI에게 — 사업·제작물 통합본

**[`BUSINESS_MASTER.md`](BUSINESS_MASTER.md)** — 이 저장소의 사업 철학·진행 트랙(모듈 11개)·가격·실제 제작물·에이전트 운영 원칙·미결 결정 게이트를 **한 파일**로 정리한 인수인계 문서다. Grok·ChatGPT·Gemini·Claude·Copilot 어느 쪽이든 이 파일 하나로 맥락을 잡고 이어서 일할 수 있다.

- 이어서 일할 때: `AGENTS.md`(규칙) → `STATE.md`(현재 상태) → `vault/00-index.md`(지식 지도) 순서.
- 이 저장소는 **공개**다. 개인정보·키·계좌·연락처는 쓰지 않는다.

## Quick start

1. Fork this repo (or let Bridge Bot scaffold a fresh one).
2. Connect your GitHub at grok.com/connectors — one OAuth tap.
3. Tell Bridge Bot: "set up my bridge." It walks you through connectors, scaffold, and verification.
4. Verify: ask it to push a test file and confirm another connected AI can read it.

## What's in the repo

- **SETUP.md** — the full bridge instructions. Any AI can read this and run the setup. This is what makes the bot disposable: delete it, and the knowledge survives in the repo.
- **AGENTS.md** — standing rules every AI reads before working.
- **STATE.md** — status snapshot: connectors, token rotation, rate limits, last verification.
- **HANDOFF.md** — append-only session notes for cross-AI continuity.
- **SECURITY.md** — token hygiene, 2FA, revocation, rotation, data residency.

## Update checks

Every session, the bot reads the version line in SETUP.md and compares it to this canonical repo. If a newer template is available, it tells you — never auto-applies. Updates are opt-in so forks stay stable.

## Security

- Private repo recommended — the single point you can audit and delete.
- No secrets in repo files; references to a vault only (1Password recommended).
- Review OAuth grants after connecting; the `repo` scope is full read-write.
- Quarterly token rotation, logged in STATE.md.
- 2FA via authenticator app or passkey; backup codes in the vault, never in chat.

## License

MIT — see LICENSE.
