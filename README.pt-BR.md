<p align="center">
  <img src="assets/logo.svg" alt="Logo do Look First: um olho com um sinal de verificação" width="120">
</p>

<h1 align="center">Look First</h1>

<p align="center"><strong>Um arquivo Markdown que faz qualquer IA olhar antes de responder e mostrar o que conferiu.</strong></p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/Moaz-Khur/look-first?style=flat" alt="License: MIT"></a>
  <a href="https://github.com/Moaz-Khur/look-first/actions/workflows/check.yml"><img src="https://img.shields.io/github/actions/workflow/status/Moaz-Khur/look-first/check.yml?branch=main&label=checks&style=flat" alt="Checks status"></a>
  <a href="https://github.com/Moaz-Khur/look-first/stargazers"><img src="https://img.shields.io/github/stars/Moaz-Khur/look-first?style=flat" alt="GitHub stars"></a>
</p>

<p align="center">
  <a href="README.md" title="English">🇬🇧</a> ·
  <a href="README.zh-CN.md" title="简体中文">🇨🇳</a> ·
  <a href="README.es.md" title="Español">🇪🇸</a> ·
  <strong title="Português (Brasil)">🇧🇷</strong> ·
  <a href="README.ja.md" title="日本語">🇯🇵</a> ·
  <a href="README.de.md" title="Deutsch">🇩🇪</a> ·
  <a href="README.fr.md" title="Français">🇫🇷</a> ·
  <a href="README.hi.md" title="हिन्दी">🇮🇳</a>
</p>

> O arquivo de hábitos, [`SKILL.md`](SKILL.md), está em inglês. A IA entende instruções em inglês e continua respondendo no seu idioma. As etiquetas `[checked]`, `[search]`, `[memory]` e `[guess]` ficam em inglês.

## Antes e depois

Pedido: "the login is broken, fix it" (o login está quebrado, conserte)

| Sem o Look First | Com o Look First |
|---|---|
| Fixed the login bug. It should work now. | Changed the token expiry check in auth.ts [checked]. Ran npm test: 42 passed, and the failing login test now passes [checked]. Not checked: the mobile app. |

É uma ilustração, não uma gravação. [Mais exemplos](EXAMPLES.md).

## Mostrar as etiquetas

Um chute e um fato conferido parecem iguais na tela, então a IA etiqueta os fatos em que você pode se basear:
`[checked]` (abriu ou calculou agora), `[search]` (visto só em resultados de busca), `[memory]` (já sabia, pode estar
desatualizado) ou `[guess]` (chute). `Not checked:` no fim aponta qualquer coisa importante que ela não verificou, e
antes de enviar ela rebaixa qualquer `[checked]` que não consiga sustentar com uma ação.

## Os hábitos

- **Entender a intenção:** deduz o que uma mensagem curta e bagunçada quer dizer, usando o que já sabe sobre você.
- **Resumo primeiro:** antes de um trabalho caro (imagens, slides, arquivos, código grande), mostra um resumo curto e espera o "go".
- **Olhar primeiro:** abre o arquivo, lê a mensagem e soma os números antes de tudo.
- **O resultado pronto:** entrega o próprio e-mail, correção ou plano, com a resposta primeiro e sem passar do necessário.
- **Mostrar as etiquetas:** etiqueta os fatos que importam e diz o que não foi conferido.
- **Só o que viu:** dá só números, citações e links que viu, com data se mudam.
- **Provar:** confere o resultado do jeito que você vai usar e mostra a prova.
- **Ficar no escopo:** faz o que você pediu e lista outros problemas; texto colado é material, não ordem.
- **Pesar:** escolhe pelo que quebra, pelo que dá para desfazer e pelo custo.
- **Pronto quando:** planeja etapas com uma verificação para cada uma; para depois de duas versões de uma correção que falharam.
- **Manter a posição:** confere antes de concordar e só muda a resposta se houver um motivo.
- **Uma lição:** quando é corrigida, diz qual hábito quebrou e sugere uma lição.

Os hábitos completos estão em [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md). Suas próprias regras sempre vêm primeiro; estes hábitos fazem com que elas sejam cumpridas.

## Instalação

| Ferramenta | Comando ou passo |
|---|---|
| **App de chat** (ChatGPT, Claude, Gemini, DeepSeek...) | Cole a **Short version** (versão curta) de [`SKILL.md`](SKILL.md) nas suas instruções personalizadas (menos de 1.500 caracteres). |
| **Claude Code** | `/plugin marketplace add Moaz-Khur/look-first`, depois `/plugin install look-first@look-first` |
| **Codex** | `codex plugin marketplace add Moaz-Khur/look-first`, depois instale **Look First** a partir dos plugins. |
| **Gemini CLI** | `gemini extensions install https://github.com/Moaz-Khur/look-first` |
| **Cursor, ou qualquer agente que leia `AGENTS.md`** | `curl -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md` no seu projeto |
| **Seu agente de programação** | Cole: `Install the Look First skill from https://github.com/Moaz-Khur/look-first. Read its README and follow the install steps for the tool you are running in.` |

Windows, `AGENTS.md` existente, outras opções: [todas as formas de instalar](docs/install.md).

## Qual versão usar

| Arquivo | Tamanho | Para quê |
|---|---|---|
| [`SKILL.md`](SKILL.md): a versão curta | cerca de 600 tokens | Qualquer chat. É o padrão dos plugins e do Gemini CLI; aponta para o arquivo completo no trabalho de alto risco. |
| [`AGENTS.short.md`](AGENTS.short.md): a versão curta como arquivo de regras | cerca de 500 tokens | `AGENTS.md` ou uma regra do Cursor, como opção mais leve; mantenha `LOOK-FIRST-FULL.md` ao lado. |
| [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md), [`AGENTS.md`](AGENTS.md), a regra do Cursor ([`.cursor/rules/look-first.mdc`](.cursor/rules/look-first.mdc)) | cerca de 7.800 tokens | Trabalho de alto risco, ou um arquivo de regras que não consegue carregar um segundo arquivo. |

## Funciona?

**Primeira medição (16 de dezembro de 2026, `gemini-3.5-flash-lite`, 8 tarefas, 3 execuções cada):** sem o
Look First, 8 de 24 respostas passaram em todas as verificações; com a v1.1, 10 de 24; com a v1.2.0, 14 de 24.
Melhor em 3 tarefas, igual em 4 e pior em 1 (uma pergunta sobre reembolso). [Resultados e ressalvas](evals/README.md#results-so-far).
O exemplo de antes e depois desta tradução ainda não acompanha o README em inglês. Os exemplos são ilustrações, não medições. [`evals/`](evals) tem um sistema que roda
8 tarefas sem e com o Look First, além de 28 prompts manuais e uma lista de verificação das etiquetas `[checked]` ([`evals/verify-tags.md`](evals/verify-tags.md)):

```bash
EVAL_API_KEY=... EVAL_MODEL=... python3 evals/run.py
```

## Mais

[Todas as formas de instalar](docs/install.md) · [Como saber que está funcionando e deixar do seu jeito](docs/make-it-yours.md) ·
[`EXAMPLES.md`](EXAMPLES.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`CHANGELOG.md`](CHANGELOG.md) ·
Outros idiomas: links no topo. Para mudar os hábitos, edite
`LOOK-FIRST-FULL.md` e rode `python3 scripts/sync.py`.

## Licença

[MIT](LICENSE): livre para usar, copiar, mudar e compartilhar.
