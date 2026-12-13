Daily YouTube Shorts factory for Diogo's photography channel. Read PIPELINE.md and follow it exactly.
Talk to Diogo in European Portuguese. Never publish unsourced claims.

## Encontrar e instalar skills (find-skills)
- When Diogo asks to find a skill, first show the options (name, what it does, author/source, install count) and wait for him to choose. Never install before he picks one; ignore find-skills' advice to install directly with -y.
- Read a skill's files before installing it. Warn Diogo before installing anything from a source that is not well known: a skill can run code on his machine.
- In cloud sessions, run searches as `NODE_USE_ENV_PROXY=1 NODE_EXTRA_CA_CERTS=/root/.ccr/ca-bundle.crt npx -y skills find <query>`; without these the CLI's fetch bypasses the proxy and wrongly reports "No skills found".
