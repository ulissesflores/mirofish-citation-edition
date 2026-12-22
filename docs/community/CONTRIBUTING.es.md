<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Cómo contribuir

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · **Español** · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Gracias por echar un vistazo. Este repositorio es una edición de cita multilingüe, no oficial, del motor de predicción multiagente MiroFish, derivada del proyecto original (`666ghj/MiroFish`) bajo la GNU Affero General Public License v3.0.

## Dónde va cada cambio

- Un problema en el propio motor (un bug, una funcionalidad, una falla de seguridad en el código original): repórtalo en el proyecto original. Esta edición no cambia el comportamiento del motor.
- Un problema en lo que esta edición añade (los metadatos de cita, la documentación traducida, la atribución en `NOTICE.md`, el build del contenedor): abre una issue o un pull request aquí.

## Configuración

```bash
npm run setup:all
npm run dev
```

## Reglas

1. **Conserva la licencia y los avisos del proyecto original.** `LICENSE` (AGPL-3.0) y la atribución en `NOTICE.md` deben permanecer intactos; un cambio que los elimine o los debilite no se acepta.
2. **Nunca modifiques directamente la versión archivada.** La tag `v0.1.2-citation.1` y su registro de DOI son fijos; una corrección va en un nuevo release.
3. **Mantén `CITATION.cff` y `.zenodo.json` consistentes** entre sí y con el README.
4. **Sin datos privados.** Sin rutas personales, tokens ni direcciones de correo privadas.

## Pull requests

Describe qué cambió y por qué en pocas líneas. Mantén los commits pequeños; los mensajes de commit van en inglés, en imperativo, con un título de máximo 50 caracteres. Los cambios llegan a `main` solo mediante un pull request que pase las verificaciones del CI.

Al contribuir, aceptas que tu contribución se licencie bajo AGPL-3.0, como se indica en `LICENSE`.

## Seguridad

Reporta las vulnerabilidades en el código de esta edición de forma privada; consulta `SECURITY.md`. Las vulnerabilidades en el motor original van al proyecto original.

La participación se rige por el [Código de Conducta](../../CODE_OF_CONDUCT.md).
