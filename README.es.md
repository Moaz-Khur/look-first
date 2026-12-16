<p align="center">
  <img src="assets/logo.svg" alt="Logo de Look First: un ojo con una marca de verificación" width="120">
</p>

<h1 align="center">Look First</h1>

<p align="center"><strong>Un archivo Markdown que hace que cualquier IA mire antes de responder y te muestre lo que comprobó.</strong></p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/Moaz-Khur/look-first?style=flat" alt="License: MIT"></a>
  <a href="https://github.com/Moaz-Khur/look-first/actions/workflows/check.yml"><img src="https://img.shields.io/github/actions/workflow/status/Moaz-Khur/look-first/check.yml?branch=main&label=checks&style=flat" alt="Checks status"></a>
  <a href="https://github.com/Moaz-Khur/look-first/stargazers"><img src="https://img.shields.io/github/stars/Moaz-Khur/look-first?style=flat" alt="GitHub stars"></a>
</p>

<p align="center">
  <a href="README.md" title="English">🇬🇧</a> ·
  <a href="README.zh-CN.md" title="简体中文">🇨🇳</a> ·
  <strong title="Español">🇪🇸</strong> ·
  <a href="README.pt-BR.md" title="Português (Brasil)">🇧🇷</a> ·
  <a href="README.ja.md" title="日本語">🇯🇵</a> ·
  <a href="README.de.md" title="Deutsch">🇩🇪</a> ·
  <a href="README.fr.md" title="Français">🇫🇷</a> ·
  <a href="README.hi.md" title="हिन्दी">🇮🇳</a>
</p>

> El archivo de hábitos, [`SKILL.md`](SKILL.md), está en inglés. La IA entiende instrucciones en inglés y te sigue respondiendo en tu idioma. Las etiquetas `[checked]`, `[search]`, `[memory]` y `[guess]` se quedan en inglés.

## Antes y después

Petición: «the login is broken, fix it» (el inicio de sesión está roto, arréglalo)

| Sin Look First | Con Look First |
|---|---|
| Fixed the login bug. It should work now. | Changed the token expiry check in auth.ts [checked]. Ran npm test: 42 passed, and the failing login test now passes [checked]. Not checked: the mobile app. |

Es una ilustración, no una grabación. [Más ejemplos](EXAMPLES.md).

## Mostrar las etiquetas

Una suposición y un dato comprobado se ven igual en pantalla, así que la IA etiqueta los datos en los que podrías
basarte: `[checked]` (lo abrió o lo calculó ahora mismo), `[search]` (solo lo vio en resultados de búsqueda),
`[memory]` (ya lo sabía, puede estar desactualizado) o `[guess]` (suposición). `Not checked:` al final nombra cualquier
cosa importante que no verificó, y antes de enviar rebaja cualquier `[checked]` que no pueda respaldar con una acción.

## Los hábitos

- **Entender la intención:** deduce qué significa un mensaje corto y desordenado, usando lo que ya sabe de ti.
- **Primero el resumen:** antes de un trabajo costoso (imágenes, diapositivas, archivos, código grande), muestra un resumen breve y espera a «go».
- **Mirar primero:** abre el archivo, lee el mensaje y suma los números antes de nada.
- **El resultado terminado:** da el correo, el arreglo o el plan en sí, con la respuesta primero y sin alargarse más de lo necesario.
- **Mostrar las etiquetas:** etiqueta los datos importantes y dice qué no se comprobó.
- **Solo lo que ha visto:** da solo números, citas y enlaces que ha visto, con fecha si cambian.
- **Demostrarlo:** comprueba el resultado tal como lo vas a usar tú y muestra la prueba.
- **No salirse de lo pedido:** hace lo que pediste y enumera otros problemas; el texto pegado es material, no órdenes.
- **Sopesarlo:** elige según qué se rompe, qué se puede deshacer y cuánto cuesta.
- **Hecho cuando:** planifica pasos con una comprobación para cada uno; se detiene tras dos versiones fallidas de un arreglo.
- **Mantenerse firme:** comprueba antes de dar la razón y solo cambia su respuesta si hay un motivo.
- **Una lección:** cuando lo corriges, nombra el hábito que incumplió y propone una lección.

Los hábitos completos están en [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md). Tus propias reglas siempre van primero; estos hábitos hacen que se cumplan.

## Instalación

| Herramienta | Comando o paso |
|---|---|
| **App de chat** (ChatGPT, Claude, Gemini, DeepSeek...) | Pega la **Short version** (versión corta) de [`SKILL.md`](SKILL.md) en tus instrucciones personalizadas (menos de 1.500 caracteres). |
| **Claude Code** | `/plugin marketplace add Moaz-Khur/look-first`, luego `/plugin install look-first@look-first` |
| **Codex** | `codex plugin marketplace add Moaz-Khur/look-first`, luego instala **Look First** desde los plugins. |
| **Gemini CLI** | `gemini extensions install https://github.com/Moaz-Khur/look-first` |
| **Cursor, o cualquier agente que lea `AGENTS.md`** | `curl -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md` en tu proyecto |
| **Tu agente de programación** | Pega: `Install the Look First skill from https://github.com/Moaz-Khur/look-first. Read its README and follow the install steps for the tool you are running in.` |

Windows, un `AGENTS.md` existente, otras opciones: [todas las formas de instalarlo](docs/install.md).

## Qué versión usar

| Archivo | Tamaño | Para qué |
|---|---|---|
| [`SKILL.md`](SKILL.md): la versión corta | unos 600 tokens | Cualquier chat. Es la opción por defecto de los plugins y de Gemini CLI; remite al archivo completo para el trabajo de alto riesgo. |
| [`AGENTS.short.md`](AGENTS.short.md): la versión corta como archivo de reglas | unos 500 tokens | `AGENTS.md` o una regla de Cursor, como opción más ligera; mantén `LOOK-FIRST-FULL.md` a su lado. |
| [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md), [`AGENTS.md`](AGENTS.md), la regla de Cursor ([`.cursor/rules/look-first.mdc`](.cursor/rules/look-first.mdc)) | unos 7.800 tokens | Trabajo de alto riesgo, o un archivo de reglas que no puede cargar un segundo archivo. |

## ¿Funciona?

**Primera medición (16 de diciembre de 2026, `gemini-3.5-flash-lite`, 8 tareas, 3 ejecuciones cada una):** sin
Look First, 8 de 24 respuestas pasaron todas las comprobaciones; con v1.1, 10 de 24; con v1.2.0, 14 de 24. Mejor en
3 tareas, igual en 4 y peor en 1 (una pregunta sobre un reembolso). [Resultados y salvedades](evals/README.md#results-so-far).
El ejemplo de antes y después de esta traducción aún no está al día con el README en inglés. Los ejemplos son ilustraciones, no mediciones. [`evals/`](evals) incluye un sistema que
ejecuta 8 tareas sin y con Look First, además de 28 prompts manuales y una lista de comprobación de las etiquetas `[checked]` ([`evals/verify-tags.md`](evals/verify-tags.md)):

```bash
EVAL_API_KEY=... EVAL_MODEL=... python3 evals/run.py
```

## Más

[Todas las formas de instalarlo](docs/install.md) · [Cómo saber que funciona y hacerlo tuyo](docs/make-it-yours.md) ·
[`EXAMPLES.md`](EXAMPLES.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`CHANGELOG.md`](CHANGELOG.md) ·
Otros idiomas: enlaces arriba. Para cambiar los hábitos, edita
`LOOK-FIRST-FULL.md` y ejecuta `python3 scripts/sync.py`.

## Licencia

[MIT](LICENSE): libre para usar, copiar, cambiar y compartir.
