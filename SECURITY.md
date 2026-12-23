# Security policy

This repository is an unofficial multilingual citation edition of an open-source multi-agent prediction engine. The engine is a web application: a Flask backend (port 5001) and a Vue frontend (port 3000), started by `npm run dev`, or by the upstream Docker image named in `docker-compose.yml`, on the machine of whoever uses it. It accepts the documents a user uploads (kept in `backend/uploads/`) and sends their text to the language-model endpoint and to the Zep memory service named in `.env`. The API keys live only in that user's own `.env` file, which is never published: the repository ships `.env.example` with placeholders.

## What counts as a security issue here

- Code in `backend/` (the HTTP endpoints in `backend/app/api/` and the document upload), `frontend/` and the build files that executes untrusted input, exposes a key from `.env`, writes outside the paths it documents, or overwrites a frozen file.
- A vulnerable dependency (`backend/requirements.txt`, `backend/uv.lock`, `package-lock.json`, `frontend/package-lock.json`) that matters for running the code.
- Personal or secret data that was published by mistake.

Scientific or editorial disagreements (a wrong assumption, a mis-stated result) are not security issues; open a public
issue for those.

## Reporting

Report a vulnerability privately at
https://github.com/ulissesflores/mirofish-citation-edition/security/advisories/new (the "Security" tab, "Report a vulnerability").
Do not open a public issue for a security problem. Please include what you ran, what you expected and what happened.

## Disclosure

You can expect an acknowledgement within 14 days and a decision on whether the report is in scope within 30 days. A
confirmed vulnerability is disclosed in a public security advisory once a fix is published, or after 90 days if no fix is
possible, crediting the reporter unless they ask otherwise. Frozen content (the archived release) is corrected by a dated
erratum or a new version, never by silently editing a sealed file.

## Supported versions

Only the latest tagged release and the main branch are maintained, and only for the issues above.
