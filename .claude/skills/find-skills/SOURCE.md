Source: https://github.com/vercel-labs/skills (skills/find-skills), MIT licence, copied 31 Dec 2026 at commit d39719a.

## Running the search in this cloud environment
skills.sh is on the environment allowlist (31 Dec 2026). Node's fetch ignores the proxy unless told, so run:
NODE_USE_ENV_PROXY=1 NODE_EXTRA_CA_CERTS=/root/.ccr/ca-bundle.crt DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills find "<query>"
Run it from a scratch folder, not the repo. Keep telemetry off. Never install a found skill without the owner's OK; read its SKILL.md and check stars/licence first.
