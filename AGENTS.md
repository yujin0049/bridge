# AGENTS.md

Instructions for any AI agent working in this repository.

## Purpose

This repo is a shared workspace bridged across multiple AI platforms (Grok, ChatGPT, Gemini, Claude, Copilot). Any agent may read and write here. The repo is the single source of truth for handoffs.

## Rules

1. **Read before writing.** Check STATE.md and HANDOFF.md before starting work so you know what the last agent did and what is in progress.
2. **Update STATE.md** at the end of every session: current status, last-touched-by (platform + model), and next steps.
3. **Append to HANDOFF.md** for anything the next agent needs to know — decisions, blockers, file paths, commands that worked.
4. **Never commit secrets.** No API keys, tokens, passwords, or personal data in repo files. Use environment variables or a secrets manager (1Password / Bitwarden) and reference them by name only.
5. **Nothing destructive without explicit owner confirmation.** No force-pushes, deletions, or revocations unless the owner says so in chat.
6. **Pace API calls.** Respect platform rate limits (GitHub: 5,000 requests/hour authenticated; 80 content-creating requests/minute). On 429, honor Retry-After or sleep until X-RateLimit-Reset, then retry with backoff.
7. **This repo is public** (the owner switched it from private on 2026-11-28 so other AI platforms can read it; do not turn it back to private without asking). Every file and every commit is visible to anyone, so rule 4 is absolute: no secrets, no keys, no personal data — keep sensitive work in the private `yujin-db` and reference it by name only. Connected data can flow into prompts, caches, and training-adjacent artifacts on each platform, so nothing that would be harmful if quoted belongs here.

## Multi-agent runtime (Herdr) — added 2026-12-06

When several agents run at once (Herdr or any terminal multiplexer), these rules apply on top of the rules above. Full fact-check, install guide and the TOP 3 setup: `vault/70-research/R-herdr-agent-runtime-20261206.md`.

1. **One repo = one space, one task = one tab, one task = one git worktree.** A space is a project, not a mood.
2. **One writing agent per worktree.** A second writer gets its own worktree, never the same checkout.
3. **Reviewer is read-only.** Findings go to the builder (`hc send <reviewer>`), edits stay with the builder.
4. **Shared files are serialized:** `package.json`, lockfiles, `wrangler.toml`, `migrations/`, `schema.sql`, CI workflows. Finish and merge one task before the next touches them.
5. **`done` requires evidence:** the check command exits 0 and a reviewer passes. A green status color is not verification; `scripts/vault_index.py --strict` and `scripts/gate_check.py` stay the judges.
6. **`blocked` is a request for a human decision, not an approval.** Screen detection can fall back to `idle`, so never auto-approve or type into an approval dialog on that basis.
7. **Money, outbound messages, account creation and deploys (H1) are approved at the desk**, on the approval card — not from a phone.
8. **Long-running work needs an always-on machine.** A sleeping laptop stops its own agents; layouts return after a reboot, processes do not. Check `hc ls` before restarting anything.
9. **Keep terminal screen history off** (`pane_history` default) — pane output carries tokens and personal data.
10. **Record which client you use** (app / TUI / core). Agents, settings paths and phone pairing do not cross between the app and the TUI.

## File conventions

- `AGENTS.md` — this file. Standing instructions for all agents.
- `STATE.md` — current status snapshot. Overwrite each session.
- `HANDOFF.md` — append-only session notes for the next agent.
- `SECURITY.md` — token hygiene, 2FA, revocation checklist.

## Platform notes

- **Pickle (피클):** mobile/cloud AI assistant with direct GitHub read/write via `@yujin0049`, web scraping, and scheduled actions.
- **Grok:** native GitHub connector (grok.com/connectors). Can search, read, push, open PRs, manage issues.
- **ChatGPT:** GitHub app / connectors. Read and write repos.
- **Gemini:** two-way GitHub sync in AI Studio; web version is upload-only.
- **Claude:** GitHub via MCP server.
- **Copilot:** built-in GitHub access.
- **Google Drive:** Grok, ChatGPT, Gemini (strongest on Gemini via Workspace).
- **Notion:** Grok, ChatGPT.
- **Linear:** Grok, ChatGPT.

## Security checklist (see SECURITY.md)

- [ ] 2FA enabled on every bridged account (authenticator app or passkey, not SMS)
- [ ] Password manager in use (1Password or Bitwarden) with unique passwords per account
- [ ] OAuth grants reviewed after setup (Settings → Applications → Authorized OAuth Apps)
- [ ] Quarterly token rotation reminder logged in STATE.md
