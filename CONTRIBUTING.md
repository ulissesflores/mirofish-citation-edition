# Contributing

**English** · [Português (Brasil)](docs/community/CONTRIBUTING.pt-BR.md) · [Español](docs/community/CONTRIBUTING.es.md) · [Italiano](docs/community/CONTRIBUTING.it.md) · [עברית](docs/community/CONTRIBUTING.he.md)

Thank you for looking. This repository is an unofficial multilingual citation edition of the MiroFish multi-agent prediction
engine, derived from the upstream project (`666ghj/MiroFish`) under the GNU Affero General Public License v3.0.

## Where a change goes

- A problem in the engine itself (a bug, a feature, a security issue in the upstream code): report it upstream. This edition
  does not change the engine's behaviour.
- A problem in what this edition adds (the citation metadata, the translated documentation, the attribution in `NOTICE.md`,
  the container build): open an issue or a pull request here.

## Setup

```bash
npm run setup:all
npm run dev
```

## Rules

1. **Keep the upstream licence and notices.** `LICENSE` (AGPL-3.0) and the attribution in `NOTICE.md` must stay intact; a
   change that removes or weakens them is not accepted.
2. **Never edit the archived release in place.** The tag `v0.1.2-citation.1` and its DOI record are fixed; a correction goes
   in a new release.
3. **Keep `CITATION.cff` and `.zenodo.json` consistent** with each other and with the README.
4. **No private data.** No personal paths, tokens or private e-mail addresses.

## Pull requests

Describe what changed and why in a few lines. Keep commits small; commit messages are in English, imperative, with a title of
at most 50 characters. Changes reach `main` only through a pull request that passes the CI checks.

By contributing you agree that your contribution is licensed under AGPL-3.0, as stated in `LICENSE`.

## Security

Report vulnerabilities in the code of this edition privately; see `SECURITY.md`. Vulnerabilities in the upstream engine go to
the upstream project.

Participation is governed by the [Code of Conduct](CODE_OF_CONDUCT.md).
