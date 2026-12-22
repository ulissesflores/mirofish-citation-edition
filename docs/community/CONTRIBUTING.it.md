<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Come contribuire

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md) · **Italiano** · [עברית](CONTRIBUTING.he.md)

Grazie per l'attenzione. Questo repository è un'edizione di citazione multilingue non ufficiale del motore di previsione multi-agente MiroFish,
derivata dal progetto upstream (`666ghj/MiroFish`) sotto la GNU Affero General Public License v3.0.

## Dove va una modifica

- Un problema nel motore stesso (un bug, una funzionalità, un problema di sicurezza nel codice upstream): segnalalo upstream. Questa edizione
  non cambia il comportamento del motore.
- Un problema in ciò che questa edizione aggiunge (i metadati di citazione, la documentazione tradotta, l'attribuzione in `NOTICE.md`,
  la build del container): apri una issue o una pull request qui.

## Configurazione

```bash
npm run setup:all
npm run dev
```

## Regole

1. **Mantieni la licenza e gli avvisi upstream.** `LICENSE` (AGPL-3.0) e l'attribuzione in `NOTICE.md` devono restare intatti; una
   modifica che li rimuove o li indebolisce non viene accettata.
2. **Non modificare mai direttamente la release archiviata.** Il tag `v0.1.2-citation.1` e il suo record DOI sono fissi; una correzione va
   in una nuova release.
3. **Mantieni `CITATION.cff` e `.zenodo.json` coerenti** tra loro e con il README.
4. **Nessun dato privato.** Niente percorsi personali, token o indirizzi e-mail privati.

## Pull request

Descrivi che cosa è cambiato e perché in poche righe. Tieni i commit piccoli; i messaggi di commit sono in inglese, all'imperativo, con un titolo di
al massimo 50 caratteri. Le modifiche arrivano su `main` solo tramite una pull request che supera i controlli della CI.

Contribuendo accetti che il tuo contributo sia concesso in licenza AGPL-3.0, come indicato in `LICENSE`.

## Sicurezza

Segnala in privato le vulnerabilità nel codice di questa edizione; vedi `SECURITY.md`. Le vulnerabilità nel motore upstream vanno
al progetto upstream.

La partecipazione è regolata dal [Codice di Condotta](../../CODE_OF_CONDUCT.md).
