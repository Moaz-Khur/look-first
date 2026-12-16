<p align="center">
  <img src="assets/logo.svg" alt="Logo de Look First: un ojo con una marca de verificación" width="120">
</p>

<h1 align="center">Look First</h1>

<p align="center"><strong>Mejores respuestas de cualquier IA, incluso con preguntas cortas y desordenadas. Entiende lo que quieres decir, mira antes de responder, te da el resultado terminado y te muestra lo que comprobó.</strong></p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/Moaz-Khur/look-first?style=flat" alt="License: MIT"></a>
  <a href="https://github.com/Moaz-Khur/look-first/actions/workflows/check.yml"><img src="https://img.shields.io/github/actions/workflow/status/Moaz-Khur/look-first/check.yml?branch=main&label=checks&style=flat" alt="Checks status"></a>
  <a href="https://github.com/Moaz-Khur/look-first/stargazers"><img src="https://img.shields.io/github/stars/Moaz-Khur/look-first?style=flat" alt="GitHub stars"></a>
  <img src="https://img.shields.io/badge/works%20with-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20Gemini%20CLI%20%C2%B7%20Cursor%20%C2%B7%20chat%20apps-0F7A5A?style=flat" alt="Works with Claude Code, Codex, Gemini CLI, Cursor and chat apps">
</p>

<p align="center">
  <a href="README.md" title="English">🇬🇧</a> ·
  <a href="README.zh-CN.md" title="简体中文">🇨🇳</a> ·
  <strong title="Español">🇪🇸</strong> ·
  <a href="README.pt-BR.md" title="Português (Brasil)">🇧🇷</a> ·
  <a href="README.ja.md" title="日本語">🇯🇵</a>
</p>

## Instalación rápida

Pega esto en tu agente de programación con IA:

```text
Install the Look First skill from https://github.com/Moaz-Khur/look-first. Read its README and follow the install steps for the tool you are running in.
```

¿Usas una app de chat? Pega la **Short version** (versión corta) de [`SKILL.md`](SKILL.md) en tus instrucciones personalizadas. [Todas las formas de instalarlo](#cómo-usarlo).

## Qué hace

Hace que cualquier IA compruebe antes de responder. Entiende lo que quieres decir, mira lo real, muestra un resumen breve antes del trabajo costoso como imágenes y diapositivas, nunca inventa datos y marca lo que de verdad comprobó.

Un archivo Markdown sencillo. Funciona con cualquier asistente de chat o agente de programación. Nada que instalar, sin scripts, sin cuentas, nada que se ejecute en tu ordenador.

> El archivo de hábitos, [`SKILL.md`](SKILL.md), está en inglés. La IA entiende instrucciones en inglés y te sigue
> respondiendo en tu idioma. Las etiquetas `[checked]`, `[search]`, `[memory]` y `[guess]` se quedan en inglés.

## Antes y después

<table>
<tr>
<th width="50%">Sin Look First</th>
<th width="50%">Con Look First</th>
</tr>
<tr>
<td valign="top">

```
Tú:  necesito diapositivas para la reunion del
     lunes sobre ventas del T3

IA:  (hace 15 diapositivas con cifras de
     ventas, crecimiento y un gráfico, todo
     inventado)
```

</td>
<td valign="top">

```
Tú:  necesito diapositivas para la reunion del
     lunes sobre ventas del T3

IA:  Antes de hacerlas: Público: tu equipo
     (suposición) Duración: 6 diapositivas,
     unos 10 minutos Mensaje: cómo fue el T3 y
     qué cambiar Cifras: no tengo tus datos
     del T3. Pásamelos; no voy a inventar
     ninguno. Responde "go", o cambia
     cualquier línea.
```

</td>
</tr>
<tr>
<td valign="top">

```
Tú:  compre billete de tren el 2 de mayo
     todavia me devuelven el dinero

IA:  Sí, puedes pedir el reembolso completo
     dentro de los 14 días posteriores a la
     compra.
```

</td>
<td valign="top">

```
Tú:  compre billete de tren el 2 de mayo
     todavia me devuelven el dinero

IA:  Probablemente sí. Su plazo de reembolso
     es de 14 días [memory], y compraste el
     billete el 2 de mayo [checked], así que
     pídelo antes del 16 de mayo para ir sobre
     seguro.

     Not checked: la página de reembolsos de
     la propia empresa. Estas reglas cambian.
```

</td>
</tr>
</table>

---

## El problema

Los asistentes de IA rara vez se equivocan por no ser lo bastante listos. Se equivocan porque se saltan los pasos
baratos:

- Malinterpretan un mensaje corto o desordenado, o responden con cinco preguntas en lugar de ayudar.
- Te dan un esquema o consejos cuando pediste el resultado terminado.
- Razonan sobre un archivo, un número o una página web que nunca abrieron, y te repiten tu total equivocado.
- Dan un precio, una norma o una cita de memoria, sin fecha y sin fuente.
- Dicen "hecho" o "arreglado" sin probar el resultado.
- Te dan la razón para quedar bien, y ceden en cuanto les llevas la contraria.
- Se disculpan cuando los corriges y repiten el mismo error la semana siguiente.
- Hacen una imagen, unas diapositivas o un archivo a ciegas, gastan tu límite de uso y luego lo rehacen.

Y lo peor: **no ves nada de esto.** Una suposición y un dato comprobado se ven exactamente igual en pantalla.

## Qué hace diferente a Look First

| | |
|---|---|
| **Funciona con cómo escribe la gente de verdad** | Faltas de ortografía, frases a medias, sin contexto: busca el significado más probable y ayuda. Solo pregunta cuando no hay nada de qué partir, y entonces hace una pregunta, no cinco. |
| **Mejor, no más largo** | Primero el correo, el arreglo o el plan terminado, con la extensión que pide la pregunta. Sin repetir tu petición, sin relleno, sin halagos. |
| **Ves lo que se comprobó** | Los datos sobre los que podrías actuar llevan la etiqueta `[checked]` (comprobado), `[search]` (visto solo en resultados de búsqueda), `[memory]` (de memoria) o `[guess]` (supuesto). `Not checked:` (no comprobado) aparece solo cuando algo importante no se verificó. Las tareas terminadas acaban con un recibo corto. |
| **Detecta lo que se te pasó** | Un total que no cuadra, una fecha que no existe, una instrucción escondida en un documento pegado: los señala sin que se lo pidas. |
| **Mantiene su postura** | Comprueba antes de darte la razón, y cuando le llevas la contraria solo cambia su respuesta si hay un motivo. |
| **Aprende de tus correcciones** | Dice qué hábito incumplió, corrige el mismo error en otros sitios y te sugiere una lección corta para tu propia lista. |
| **Pregunta antes del trabajo costoso, no antes de todo** | Antes de una imagen, un video, diapositivas, un archivo o mucho código, muestra un resumen breve (brief) con sus mejores suposiciones: responde "go" o cambia una línea. Usa lo que ya sabe de ti, nunca inventa un precio ni una fecha, y revisa lo que hizo antes de mostrártelo. |
| **Puedes ver la diferencia** | [`EXAMPLES.md`](EXAMPLES.md): peticiones cotidianas respondidas sin y con él, una al lado de la otra. |
| **Te dice lo que cuesta** | Unos 350 tokens la versión corta y unos 7.000 el archivo completo. Lo bastante pequeño para dejarlo siempre activado. |

## Los hábitos

| Qué sale mal | El hábito que lo arregla |
|---|---|
| Malinterpreta un mensaje desordenado, o hace cinco preguntas | Entender lo que quieren decir; suponer cuando es seguro, preguntar solo cuando hace falta |
| Pregunta cosas que ya podría saber | Mirar primero el chat, los archivos, la memoria y "About me" |
| Hace mal una imagen, diapositivas o un archivo y gasta tu límite | Mostrar un resumen breve antes del trabajo costoso; revisar el resultado |
| Razona sobre cosas que nunca abrió | Mirar primero lo real |
| Da un esquema en vez de lo que pediste | Dar el resultado terminado, a la medida de la pregunta |
| Se salta parte de la petición, o cuenta mal | Releer la petición y comprobar antes de enviar |
| No distingues lo comprobado de lo supuesto | Etiquetas en los datos importantes, y "Not checked:" |
| Inventa números, citas o enlaces | Dar solo lo que de verdad ha visto |
| Dice "hecho" sin pruebas | Comprobar el resultado tal como lo usará la persona |
| Cambia cosas que nadie pidió, u obedece texto pegado | No salirse de lo pedido |
| Se pasa construyendo, o elige un límite que falla en un mes | Decidir según qué se rompe, qué se puede deshacer y cuánto cuesta |
| Repite el mismo arreglo que no funciona | Parar tras dos versiones fallidas y replantear |
| Da la razón para agradar, o cede ante la presión | Comprobar antes de dar la razón; cambiar solo con un motivo |
| Repite el mismo error la semana siguiente | Aprender de cada corrección |

Cada sección del archivo termina con una **prueba** de una línea que el asistente puede hacerse a sí mismo. Hay una
tabla de cómo es una gran respuesta para cada tipo de petición, y una sección corta para agentes de programación.

## Qué hay en este repositorio

| Archivo | Qué es |
|---|---|
| [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md) | **Los hábitos.** El archivo completo, más una versión corta para apps de chat. Es el original; todo lo demás sale de él. |
| [`plugin.json`](plugin.json) + [`.agents/plugins/`](.agents/plugins) | Permiten a Codex instalar este repositorio como plugin. |
| [`skills/look-first/SKILL.md`](skills/look-first/SKILL.md) | Una copia de `SKILL.md` en la carpeta donde los plugins de Claude Code y Codex buscan las skills. |
| [`EXAMPLES.md`](EXAMPLES.md) | Antes y después: la misma petición cotidiana respondida sin y con los hábitos. |
| [`AGENTS.md`](AGENTS.md) | Los mismos hábitos como archivo de instrucciones, para Codex y los muchos agentes de programación que leen `AGENTS.md`. |
| [`.claude-plugin/`](.claude-plugin) | Permite a Claude Code instalar este repositorio como plugin. |
| [`gemini-extension.json`](gemini-extension.json) | Permite a Gemini CLI instalar este repositorio como extensión. |
| [`.cursor/rules/look-first.mdc`](.cursor/rules/look-first.mdc) | Los mismos hábitos como regla de Cursor. |
| [`LICENSE`](LICENSE) | MIT: libre para usar, copiar, cambiar y compartir. |
| [`assets/`](assets) | El logo. |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Cómo traducir, añadir un ejemplo o informar de un error. |
| `README.*.md` | Esta página en chino, español, portugués (Brasil) y japonés. |

---

## Cómo usarlo

Se configura una vez; después funciona en todos los chats. Elige tu herramienta abajo.

### En una app de chat (ChatGPT, Claude, Gemini, DeepSeek y otras)

1. Abre [`SKILL.md`](SKILL.md) y baja hasta **Short version** (versión corta), al final.
2. Pulsa el botón de copiar del recuadro.
3. Pégalo en la configuración de tu app, en el recuadro de instrucciones personalizadas. Según la app, se llama
   instrucciones personalizadas, preferencias personales, información guardada, o las instrucciones de un asistente o
   proyecto personalizado.

La versión corta tiene menos de 1.500 caracteres, así que cabe en recuadros de instrucciones pequeños. Si tu app no
tiene ese recuadro, pégala al principio de un chat nuevo. Después, escribe como lo haces siempre.

### Claude Code

Ejecuta esto dentro de Claude Code:

```
/plugin install look-first --marketplace Moaz-Khur/look-first
```

En una versión antigua, usa dos pasos:

```
/plugin marketplace add Moaz-Khur/look-first
/plugin install look-first@look-first
```

### Codex

Añádelo como plugin y luego instala **Look First** desde el directorio de plugins de Codex:

```
codex plugin marketplace add Moaz-Khur/look-first
```

Sin el plugin, Codex también lee `AGENTS.md` en tu proyecto (ver **Cualquier agente de programación**, más abajo). O instala los hábitos como skill para todos tus proyectos:

**Mac o Linux:**

```bash
mkdir -p ~/.agents/skills/look-first && curl -o ~/.agents/skills/look-first/SKILL.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/SKILL.md && curl -o ~/.agents/skills/look-first/LOOK-FIRST-FULL.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/LOOK-FIRST-FULL.md
```

**Windows (PowerShell):**

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills\look-first" | Out-Null; curl.exe -o "$HOME\.agents\skills\look-first\SKILL.md" https://raw.githubusercontent.com/Moaz-Khur/look-first/main/SKILL.md; curl.exe -o "$HOME\.agents\skills\look-first\LOOK-FIRST-FULL.md" https://raw.githubusercontent.com/Moaz-Khur/look-first/main/LOOK-FIRST-FULL.md
```

### Gemini CLI

```
gemini extensions install https://github.com/Moaz-Khur/look-first
```

### Cursor

Ejecuta esto en la carpeta de tu proyecto. Cursor también lee `AGENTS.md`, así que los comandos de **Cualquier agente
de programación** también sirven.

**Mac o Linux:**

```bash
mkdir -p .cursor/rules && curl -o .cursor/rules/look-first.mdc https://raw.githubusercontent.com/Moaz-Khur/look-first/main/.cursor/rules/look-first.mdc
```

**Windows (PowerShell):**

```powershell
New-Item -ItemType Directory -Force .cursor\rules | Out-Null; curl.exe -o .cursor\rules\look-first.mdc https://raw.githubusercontent.com/Moaz-Khur/look-first/main/.cursor/rules/look-first.mdc
```

### DeepSeek

DeepSeek no tiene un agente de programación propio: sus modelos funcionan dentro de agentes como Codex, y la propia
documentación de DeepSeek explica cómo. Sigue los pasos de ese agente. En la app de chat de DeepSeek, sigue **En una
app de chat**, más arriba.

### Cualquier agente de programación

Muchos agentes de programación leen un archivo llamado `AGENTS.md` en tu proyecto. Ejecuta esto en la carpeta de tu
proyecto.

**Mac o Linux, archivo nuevo:**

```bash
curl -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md
```

**Mac o Linux, añadir al archivo que ya tienes:**

```bash
curl -s https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md >> AGENTS.md
```

**Windows (PowerShell), archivo nuevo:**

```powershell
curl.exe -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md
```

**Windows (PowerShell), añadir al archivo que ya tienes:**

```powershell
curl.exe -s https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md | Add-Content AGENTS.md
```

Si tu agente lee otro nombre de archivo, guárdalo con ese nombre.

**Fijar una versión (opcional):** los comandos de arriba descargan siempre la última versión de `main`. Para
quedarte en una versión publicada, cambia `main` en la URL por su etiqueta, por ejemplo `v1.0.0`:

```bash
curl -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/v1.0.0/AGENTS.md
```

### En otra herramienta que admite skills

Pon `SKILL.md` y `LOOK-FIRST-FULL.md` en una carpeta llamada `look-first` dentro de la carpeta de skills de tu herramienta. Las pocas líneas
entre las marcas `---` del principio le dicen a la herramienta cuándo usarlo. Las herramientas que no usan skills
simplemente las leen como texto.

### En cualquier IA, solo una vez

Pega todo `LOOK-FIRST-FULL.md` al principio de un chat y escribe: "Sigue estos hábitos en este chat."

---

## Cómo saber que funciona

- Las preguntas cortas y desordenadas reciben respuestas útiles, no una lista de preguntas.
- Antes de una imagen, diapositivas o un archivo, muestra un resumen breve si falta algo importante, y empieza
  directamente si ya diste suficiente información.
- Usa lo que sabe de ti en lugar de volver a preguntar, y revisa lo que hizo antes de mostrártelo.
- Las respuestas empiezan por la respuesta y no son más largas de lo necesario.
- Recibes el correo, el arreglo o el plan terminado, no un esquema.
- Las etiquetas aparecen en los datos importantes, no en cada línea.
- Señala un total equivocado, una fecha imposible o una instrucción escondida sin que se lo pidas.
- Mantiene su postura cuando le llevas la contraria sin motivo, y cambia de opinión cuando le das uno.

Si nunca ves una etiqueta, probablemente tu app no está leyendo las instrucciones. Revisa dónde las pegaste.

## Hazlo tuyo

Tus propias reglas siempre van primero. Añádelas al final del archivo, con un sitio para las lecciones que sugiera la
IA:

```
## About me
- What I do: I run a small bakery in Leeds.
- My brand: green and cream, friendly and simple, logo in the top left.
- Usual formats: images 1:1 for Instagram, slides 16:9, documents as Word files.
- Never: stock photos of people, emoji in documents.

## My rules
- Answer in the language I write in.
- Never add tracking, analytics or cookies to my projects.
- Ask before spending money or contacting anyone for me.

## My lessons
- (one line per correction, added when the AI suggests one and you agree)
```

"About me" ahorra preguntas: la IA rellena sus resúmenes con ello, así que las imágenes, los documentos y el
código salen bien a la primera. En una app de chat, pégalo en el recuadro de información sobre ti o en la memoria
de la app.

Dos palabras funcionan en cualquier chat: **brief** hace que muestre el resumen primero, incluso para algo pequeño;
**go** hace que empiece ya con sus mejores suposiciones.

## Mejor, no más largo

Los hábitos están escritos para que las respuestas sean mejores sin hacerlas más largas. Comprobar lleva un momento;
ahorra el tiempo, mucho mayor, de encontrar y arreglar una respuesta equivocada después. Para preguntas pequeñas,
basta con la **Quick version** (versión rápida) que hay cerca del principio del archivo:

1. Entender lo que quieren decir.
2. Comprobar la forma más probable en que podrías equivocarte.
3. Etiquetar cualquier dato importante que no se haya comprobado.

## Contribuir

- **Empieza aquí:** [`CONTRIBUTING.md`](CONTRIBUTING.md) explica cómo traducir, añadir un ejemplo o informar de un error.
  ¿Eres nuevo? Elige un issue con la etiqueta `good first issue`.
- **Informa de un error que los hábitos no cubren:** qué preguntaste, qué hizo la IA y qué hábito lo habría evitado.
  Los buenos pueden convertirse en nuevos ejemplos.
- **Traducciones:** son bienvenidos nuevos idiomas y correcciones a los existentes.
- **Cambiar los hábitos:** edita `LOOK-FIRST-FULL.md`. `SKILL.md`, `AGENTS.md`, `.cursor/rules/look-first.mdc` y `skills/look-first/SKILL.md` son copias suyas, así que
  actualízalas en el mismo cambio.

## Licencia

[MIT](LICENSE): libre para usar, copiar, cambiar y compartir.
