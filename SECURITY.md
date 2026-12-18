# SECURITY.md

Token hygiene, 2FA, and revocation for this bridged workspace.

## Passwords

Use a password manager — **1Password** (recommended) or **Bitwarden** (open source). Every bridged account gets a unique, strong password stored in the vault. Never reuse passwords across platforms.

## 2FA

- Enable on every bridged account.
- Prefer authenticator apps or passkeys. Avoid SMS (GitHub is deprecating SMS for sensitive actions).
- Store TOTP backup codes in the password manager. 1Password can store and autofill TOTP codes.
- **Never read a live 2FA code aloud in chat.** Codes stay in the authenticator app.

## OAuth scope awareness

The GitHub `repo` scope is coarse: full read-write on every repo the user can touch, not just this one. After connecting, review grants at Settings → Applications → Authorized OAuth Apps and revoke anything unrecognized.

## Revocation paths

- GitHub: Settings → Applications → Authorized OAuth Apps / Installed GitHub Apps
- ChatGPT: Settings → Apps & connectors
- Each platform has an equivalent — find it during setup and note it here.

## Rotation

Quarterly: review and rotate all connected tokens. Log the date in STATE.md. Tokens persist until manually revoked, so a breach of one platform exposes standing access to everything else.

## Central secret vault (2026-12-18)

**Agents do not hold values; they hold names.** Multi-agent apps read their keys from **one** central store (Azure Key Vault, or an OS keychain / password-manager CLI locally) instead of carrying copies per app. The repo holds **variable names only** — never values.

- Read access is **identity-based and least-privilege**; prefer a **separate credential per agent** so one leak is not a full leak.
- **Rotation first:** a leak is handled by rotating in **one place** — rehearse that procedure once, or `revoke` is only a sentence.
- **Fail closed:** if the store cannot be read, stop — never fall back to a default or a stale value.
- **Never** put keys in prompts, chat, screenshots, logs, URLs, or `/.env` committed files. Session cookies are credentials too.
- Design note and limits: `vault/70-research/R-ai-governance-gateway-20261123.md` §4.7.

## Data residency

Connected data can flow into prompts, caches, summaries, and training-adjacent artifacts, sometimes via downstream subprocessors. Mitigations: keep this repo private, put no secrets or personal data in repo files, only references to a vault, prefer connectors with documented retention policies, and audit what each platform has indexed.

## Reporting vulnerabilities

This is an open-source template. If you find a security issue, open a GitHub issue or email the maintainer rather than posting it publicly. Do not include secrets, tokens, or personal data in any report.
