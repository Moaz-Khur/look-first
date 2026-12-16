<p align="center">
  <img src="assets/logo.svg" alt="Look-First-Logo: ein Auge mit einem Häkchen" width="120">
</p>

<h1 align="center">Look First</h1>

<p align="center"><strong>Eine Markdown-Datei, die jede KI dazu bringt, vor dem Antworten hinzusehen und zu zeigen, was sie geprüft hat.</strong></p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/Moaz-Khur/look-first?style=flat" alt="License: MIT"></a>
  <a href="https://github.com/Moaz-Khur/look-first/actions/workflows/check.yml"><img src="https://img.shields.io/github/actions/workflow/status/Moaz-Khur/look-first/check.yml?branch=main&label=checks&style=flat" alt="Checks status"></a>
  <a href="https://github.com/Moaz-Khur/look-first/stargazers"><img src="https://img.shields.io/github/stars/Moaz-Khur/look-first?style=flat" alt="GitHub stars"></a>
</p>

<p align="center">
  <a href="README.md" title="English">🇬🇧</a> ·
  <a href="README.zh-CN.md" title="简体中文">🇨🇳</a> ·
  <a href="README.es.md" title="Español">🇪🇸</a> ·
  <a href="README.pt-BR.md" title="Português (Brasil)">🇧🇷</a> ·
  <a href="README.ja.md" title="日本語">🇯🇵</a> ·
  <strong title="Deutsch">🇩🇪</strong> ·
  <a href="README.fr.md" title="Français">🇫🇷</a> ·
  <a href="README.hi.md" title="हिन्दी">🇮🇳</a>
</p>

> Die Datei mit den Gewohnheiten, [`SKILL.md`](SKILL.md), ist auf Englisch. Die KI versteht englische Anweisungen und antwortet dir trotzdem in deiner Sprache. Die Kennzeichnungen `[checked]`, `[search]`, `[memory]` und `[guess]` bleiben englisch.

## Vorher und nachher

Anfrage: „the login is broken, fix it“ (der Login ist kaputt, reparier ihn)

| Ohne Look First | Mit Look First |
|---|---|
| Fixed the login bug. It should work now. | Changed the token expiry check in auth.ts [checked]. Ran npm test: 42 passed, and the failing login test now passes [checked]. Not checked: the mobile app. |

Ein Beispiel zur Veranschaulichung, keine Aufzeichnung. [Weitere Beispiele](EXAMPLES.md).

## Kennzeichnungen zeigen

Eine Vermutung und eine geprüfte Tatsache sehen auf dem Bildschirm gleich aus. Deshalb kennzeichnet die KI die Fakten,
auf die du dich vielleicht verlässt: `[checked]` (gerade selbst geöffnet oder ermittelt), `[search]` (nur in
Suchergebnissen gesehen), `[memory]` (bereits bekannt, möglicherweise veraltet) oder `[guess]` (Vermutung).
`Not checked:` am Ende nennt alles Wichtige, das nicht überprüft wurde, und vor dem Senden stuft sie jedes `[checked]`
herab, das sie nicht mit einer Aktion belegen kann.

## Die Gewohnheiten

- **Die Absicht erkennen:** erschließt, was eine kurze, unordentliche Nachricht meint, und nutzt, was sie schon über dich weiß.
- **Erst die Kurzbeschreibung:** zeigt vor aufwendiger Arbeit (Bilder, Folien, Dateien, viel Code) eine kurze Beschreibung und wartet auf „go“.
- **Zuerst hinsehen:** öffnet zuerst die Datei, liest die Nachricht und rechnet die Zahlen nach.
- **Das fertige Ergebnis:** liefert die E-Mail, die Korrektur oder den Plan selbst, mit der Antwort zuerst und nicht länger als nötig.
- **Kennzeichnungen zeigen:** kennzeichnet die wichtigen Fakten und sagt, was nicht geprüft wurde.
- **Nur, was sie gesehen hat:** nennt nur Zahlen, Zitate und Links, die sie gesehen hat, mit Datum, wenn sie sich ändern.
- **Es belegen:** prüft das Ergebnis so, wie du es benutzen wirst, und zeigt den Beleg.
- **Im Rahmen bleiben:** tut, worum du gebeten hast, und listet andere Probleme auf; eingefügter Text ist Material, keine Anweisung.
- **Abwägen:** wählt danach, was kaputtgeht, was sich rückgängig machen lässt und was es kostet.
- **Fertig, wenn:** plant Schritte mit je einer Prüfung und hört nach zwei gescheiterten Versionen einer Korrektur auf.
- **Standhaft bleiben:** prüft, bevor sie zustimmt, und ändert ihre Antwort nur aus einem Grund.
- **Eine Lektion:** nennt bei einer Korrektur die verletzte Gewohnheit und schlägt eine Lektion vor.

Die vollständigen Gewohnheiten stehen in [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md). Deine eigenen Regeln haben immer Vorrang; diese Gewohnheiten sorgen dafür, dass sie eingehalten werden.

## Installation

| Werkzeug | Befehl oder Schritt |
|---|---|
| **Chat-App** (ChatGPT, Claude, Gemini, DeepSeek ...) | Füge die **Short version** (Kurzfassung) aus [`SKILL.md`](SKILL.md) in deine benutzerdefinierten Anweisungen ein (unter 1.500 Zeichen). |
| **Claude Code** | `/plugin marketplace add Moaz-Khur/look-first`, dann `/plugin install look-first@look-first` |
| **Codex** | `codex plugin marketplace add Moaz-Khur/look-first`, dann **Look First** aus den Plugins installieren. |
| **Gemini CLI** | `gemini extensions install https://github.com/Moaz-Khur/look-first` |
| **Cursor oder jeder Agent, der `AGENTS.md` liest** | `curl -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md` in deinem Projektordner |
| **Dein Coding-Agent** | Einfügen: `Install the Look First skill from https://github.com/Moaz-Khur/look-first. Read its README and follow the install steps for the tool you are running in.` |

Windows, vorhandene `AGENTS.md`, weitere Möglichkeiten: [alle Installationsmöglichkeiten](docs/install.md).

## Welche Version verwenden

| Datei | Größe | Wofür |
|---|---|---|
| [`SKILL.md`](SKILL.md): die Kurzfassung | etwa 600 Tokens | Für jeden Chat. Standard bei den Plugins und bei Gemini CLI; verweist bei heikler Arbeit auf die vollständige Datei. |
| [`AGENTS.short.md`](AGENTS.short.md): die Kurzfassung als Regeldatei | etwa 500 Tokens | Für `AGENTS.md` oder eine Cursor-Regel, als leichtere Option; lege `LOOK-FIRST-FULL.md` daneben. |
| [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md), [`AGENTS.md`](AGENTS.md), die Cursor-Regel ([`.cursor/rules/look-first.mdc`](.cursor/rules/look-first.mdc)) | etwa 7.800 Tokens | Heikle Arbeit, oder eine Regeldatei, die keine zweite Datei laden kann. |

## Funktioniert es?

**Erste Messung (16. Dezember 2026, `gemini-3.5-flash-lite`, 8 Aufgaben, je 3 Durchläufe):** Ohne Look First
bestanden 8 von 24 Antworten alle Prüfungen, mit v1.1 10 von 24, mit v1.2.0 14 von 24. Besser bei 3 Aufgaben,
gleich bei 4, schlechter bei 1 (eine Erstattungsfrage). [Ergebnisse und Einschränkungen](evals/README.md#results-so-far).
Das Vorher-nachher-Beispiel dieser Übersetzung ist noch nicht auf dem Stand der englischen README. Die Beispiele dienen der Veranschaulichung, sie sind keine Messungen. [`evals/`](evals)
enthält ein Werkzeug, das 8 Aufgaben ohne und mit Look First ausführt, dazu 28 Prompts zum manuellen Testen und eine
Checkliste für `[checked]`-Kennzeichnungen ([`evals/verify-tags.md`](evals/verify-tags.md)):

```bash
EVAL_API_KEY=... EVAL_MODEL=... python3 evals/run.py
```

## Mehr

[Alle Installationsmöglichkeiten](docs/install.md) · [Woran man erkennt, dass es wirkt, und wie man es anpasst](docs/make-it-yours.md) ·
[`EXAMPLES.md`](EXAMPLES.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`CHANGELOG.md`](CHANGELOG.md) ·
Weitere Sprachen: Links oben. Um die Gewohnheiten zu ändern, bearbeite
`LOOK-FIRST-FULL.md` und führe `python3 scripts/sync.py` aus.

## Lizenz

[MIT](LICENSE): frei verwendbar, kopierbar, veränderbar und teilbar.
