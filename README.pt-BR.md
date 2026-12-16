<p align="center">
  <img src="assets/logo.svg" alt="Logo do Look First: um olho com um sinal de verificado" width="120">
</p>

<h1 align="center">Look First</h1>

<p align="center"><strong>Respostas melhores de qualquer IA, mesmo com perguntas curtas e bagunçadas. Ela entende o que você quer dizer, olha antes de responder, entrega o resultado pronto e mostra o que conferiu.</strong></p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/Moaz-Khur/look-first?style=flat" alt="License: MIT"></a>
  <a href="https://github.com/Moaz-Khur/look-first/actions/workflows/check.yml"><img src="https://img.shields.io/github/actions/workflow/status/Moaz-Khur/look-first/check.yml?branch=main&label=checks&style=flat" alt="Checks status"></a>
  <a href="https://github.com/Moaz-Khur/look-first/stargazers"><img src="https://img.shields.io/github/stars/Moaz-Khur/look-first?style=flat" alt="GitHub stars"></a>
  <img src="https://img.shields.io/badge/works%20with-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20Gemini%20CLI%20%C2%B7%20Cursor%20%C2%B7%20chat%20apps-0F7A5A?style=flat" alt="Works with Claude Code, Codex, Gemini CLI, Cursor and chat apps">
</p>

<p align="center">
  <a href="README.md" title="English">🇬🇧</a> ·
  <a href="README.zh-CN.md" title="简体中文">🇨🇳</a> ·
  <a href="README.es.md" title="Español">🇪🇸</a> ·
  <strong title="Português (Brasil)">🇧🇷</strong> ·
  <a href="README.ja.md" title="日本語">🇯🇵</a>
</p>

## Instalação rápida

Cole isto no seu agente de programação com IA:

```text
Install the Look First skill from https://github.com/Moaz-Khur/look-first. Read its README and follow the install steps for the tool you are running in.
```

Usa um app de chat? Cole a **Short version** (versão curta) do [`SKILL.md`](SKILL.md) nas suas instruções personalizadas. [Todas as formas de instalar](#como-usar).

## O que faz

Faz qualquer IA conferir antes de responder. Ela entende o que você quer dizer, olha o que é real, mostra um resumo curto antes de trabalhos caros como imagens e slides, nunca inventa fatos e marca o que de fato conferiu.

Um arquivo Markdown simples. Funciona com qualquer assistente de chat ou agente de programação. Nada para instalar, sem scripts, sem contas, nada que rode no seu computador.

> O arquivo de hábitos, [`SKILL.md`](SKILL.md), está em inglês. A IA entende instruções em inglês e continua
> respondendo no seu idioma. As etiquetas `[checked]`, `[search]`, `[memory]` e `[guess]` ficam em inglês.

## Antes e depois

<table>
<tr>
<th width="50%">Sem Look First</th>
<th width="50%">Com Look First</th>
</tr>
<tr>
<td valign="top">

```
Você: preciso de slides pra reunião de segunda
      sobre vendas do 3º tri

IA:   (faz 15 slides com números de vendas,
      crescimento e um gráfico, tudo
      inventado)
```

</td>
<td valign="top">

```
Você: preciso de slides pra reunião de segunda
      sobre vendas do 3º tri

IA:   Antes de fazer: Público: sua equipe
      (palpite) Tamanho: 6 slides, cerca de 10
      minutos Mensagem: como foi o 3º tri, o
      que mudar Números: não tenho seus dados
      do 3º tri. Me mande; não vou inventar
      nenhum. Responda "go", ou mude qualquer
      linha.
```

</td>
</tr>
<tr>
<td valign="top">

```
Você: comprei passagem de trem dia 2 de maio
      ainda da pra pedir reembolso

IA:   Sim, você pode pedir reembolso total em
      até 14 dias após a compra.
```

</td>
<td valign="top">

```
Você: comprei passagem de trem dia 2 de maio
      ainda da pra pedir reembolso

IA:   Provavelmente sim. O prazo de reembolso
      deles é de 14 dias [memory], e você
      comprou a passagem em 2 de maio
      [checked], então peça antes de 16 de
      maio para garantir.

      Not checked: a página de reembolso da
      própria empresa. Essas regras mudam.
```

</td>
</tr>
</table>

---

## O problema

Assistentes de IA raramente erram por não serem inteligentes o bastante. Eles erram porque pulam os passos baratos:

- Entendem errado uma mensagem curta ou bagunçada, ou respondem com cinco perguntas em vez de ajudar.
- Entregam um esboço ou conselhos quando você pediu o resultado pronto.
- Raciocinam sobre um arquivo, um número ou uma página que nunca abriram, e repetem o seu total errado.
- Dão um preço, uma regra ou uma citação de memória, sem data e sem fonte.
- Dizem "pronto" ou "corrigido" sem testar o resultado.
- Concordam com você para agradar, e cedem quando você insiste.
- Pedem desculpas quando corrigidos e repetem o mesmo erro na semana seguinte.
- Fazem uma imagem, slides ou um arquivo no chute, gastam seu limite de uso e depois fazem tudo de novo.

E o pior: **você não vê nada disso.** Um chute e um fato conferido parecem exatamente iguais na tela.

## O que torna o Look First diferente

| | |
|---|---|
| **Funciona com o jeito que as pessoas digitam de verdade** | Erros de digitação, frases pela metade, sem contexto: ela encontra o sentido mais provável e ajuda. Só pergunta quando não há nada de onde partir, e então faz uma pergunta, não cinco. |
| **Melhor, não mais longo** | Primeiro o e-mail, a correção ou o plano pronto, do tamanho que a pergunta pede. Sem repetir o seu pedido, sem enrolação, sem elogios. |
| **Você vê o que foi conferido** | Fatos sobre os quais você pode agir recebem a etiqueta `[checked]` (conferido), `[search]` (visto só em resultados de busca), `[memory]` (de memória) ou `[guess]` (chute). `Not checked:` (não conferido) aparece só quando algo importante não foi verificado. Tarefas concluídas terminam com um recibo curto. |
| **Pega o que passou batido** | Um total que não fecha, uma data que não existe, uma instrução escondida num documento colado: ela aponta sem você pedir. |
| **Mantém a posição** | Confere antes de concordar, e quando você insiste só muda a resposta se houver um motivo. |
| **Aprende com as suas correções** | Diz qual hábito quebrou, corrige o mesmo erro em outros lugares e sugere uma lição curta para a sua própria lista. |
| **Pergunta antes do trabalho caro, não antes de tudo** | Antes de uma imagem, vídeo, slides, um arquivo ou muito código, mostra um resumo curto (brief) com seus melhores palpites: responda "go" ou mude uma linha. Usa o que já sabe sobre você, nunca inventa um preço ou uma data, e confere o que fez antes de mostrar. |
| **Você pode ver a diferença** | [`EXAMPLES.md`](EXAMPLES.md): pedidos do dia a dia respondidos sem e com ele, lado a lado. |
| **Diz quanto custa** | Cerca de 350 tokens a versão curta e cerca de 7.000 o arquivo completo. Pequeno o bastante para deixar sempre ligado. |

## Os hábitos

| O que dá errado | O hábito que resolve |
|---|---|
| Entende errado uma mensagem bagunçada, ou faz cinco perguntas | Entender o que a pessoa quer dizer; supor quando é seguro, perguntar só quando precisa |
| Pergunta coisas que já poderia saber | Olhar primeiro o chat, os arquivos, a memória e o "About me" |
| Faz errado uma imagem, slides ou um arquivo e gasta seu limite | Mostrar um resumo curto antes do trabalho caro; conferir o resultado |
| Raciocina sobre coisas que nunca abriu | Olhar a coisa real primeiro |
| Entrega um esboço em vez do que foi pedido | Entregar o resultado pronto, do tamanho da pergunta |
| Pula parte do pedido, ou conta errado | Reler o pedido e conferir antes de enviar |
| Você não distingue conferido de chute | Etiquetas nos fatos importantes, e "Not checked:" |
| Inventa números, citações ou links | Dar só o que realmente viu |
| Diz "pronto" sem prova | Conferir o resultado do jeito que a pessoa vai usar |
| Muda coisas que ninguém pediu, ou obedece texto colado | Ficar dentro do pedido |
| Constrói demais, ou escolhe um limite que falha em um mês | Decidir pelo que quebra, pelo que dá para desfazer e pelo custo |
| Repete a mesma correção que não funciona | Parar depois de duas versões que falharam e repensar |
| Concorda para agradar, ou cede à pressão | Conferir antes de concordar; mudar só com um motivo |
| Repete o mesmo erro na semana seguinte | Aprender com cada correção |

Cada seção do arquivo termina com um **teste** de uma linha que o assistente pode fazer a si mesmo. Há uma tabela de
como é uma ótima resposta para cada tipo de pedido, e uma seção curta para agentes de programação.

## O que tem neste repositório

| Arquivo | O que é |
|---|---|
| [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md) | **Os hábitos.** O arquivo completo, mais uma versão curta para apps de chat. É o original; todo o resto vem dele. |
| [`plugin.json`](plugin.json) + [`.agents/plugins/`](.agents/plugins) | Permitem que o Codex instale este repositório como plugin. |
| [`skills/look-first/SKILL.md`](skills/look-first/SKILL.md) | Uma cópia de `SKILL.md` na pasta onde os plugins do Claude Code e do Codex procuram as skills. |
| [`EXAMPLES.md`](EXAMPLES.md) | Antes e depois: o mesmo pedido do dia a dia respondido sem e com os hábitos. |
| [`AGENTS.md`](AGENTS.md) | Os mesmos hábitos como arquivo de instruções, para o Codex e os muitos agentes de programação que leem `AGENTS.md`. |
| [`.claude-plugin/`](.claude-plugin) | Permite que o Claude Code instale este repositório como plugin. |
| [`gemini-extension.json`](gemini-extension.json) | Permite que o Gemini CLI instale este repositório como extensão. |
| [`.cursor/rules/look-first.mdc`](.cursor/rules/look-first.mdc) | Os mesmos hábitos como regra do Cursor. |
| [`LICENSE`](LICENSE) | MIT: livre para usar, copiar, mudar e compartilhar. |
| [`assets/`](assets) | O logo. |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Como traduzir, adicionar um exemplo ou relatar um erro. |
| `README.*.md` | Esta página em chinês, espanhol, português (Brasil) e japonês. |

---

## Como usar

Configure uma vez; depois funciona em todos os chats. Escolha sua ferramenta abaixo.

### Num app de chat (ChatGPT, Claude, Gemini, DeepSeek e outros)

1. Abra [`SKILL.md`](SKILL.md) e role até **Short version** (versão curta), no final.
2. Clique no botão de copiar da caixa.
3. Cole nas configurações do seu app, na caixa de instruções personalizadas. Dependendo do app, isso se chama
   instruções personalizadas, preferências pessoais, informações salvas, ou as instruções de um assistente ou projeto
   personalizado.

A versão curta tem menos de 1.500 caracteres, então cabe em caixas de instruções pequenas. Se o seu app não tem essa
caixa, cole no início de um chat novo. Depois, é só digitar como você sempre digita.

### Claude Code

Rode isto dentro do Claude Code:

```
/plugin install look-first --marketplace Moaz-Khur/look-first
```

Numa versão mais antiga, use dois passos:

```
/plugin marketplace add Moaz-Khur/look-first
/plugin install look-first@look-first
```

### Codex

Adicione como plugin e depois instale o **Look First** pelo diretório de plugins do Codex:

```
codex plugin marketplace add Moaz-Khur/look-first
```

Sem o plugin, o Codex também lê o `AGENTS.md` do seu projeto (veja **Qualquer agente de programação**, mais abaixo). Ou instale os hábitos como skill para todos os projetos:

**Mac ou Linux:**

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

Rode isto na pasta do seu projeto. O Cursor também lê o `AGENTS.md`, então os comandos de **Qualquer agente de
programação** também funcionam.

**Mac ou Linux:**

```bash
mkdir -p .cursor/rules && curl -o .cursor/rules/look-first.mdc https://raw.githubusercontent.com/Moaz-Khur/look-first/main/.cursor/rules/look-first.mdc
```

**Windows (PowerShell):**

```powershell
New-Item -ItemType Directory -Force .cursor\rules | Out-Null; curl.exe -o .cursor\rules\look-first.mdc https://raw.githubusercontent.com/Moaz-Khur/look-first/main/.cursor/rules/look-first.mdc
```

### DeepSeek

O DeepSeek não tem um agente de programação próprio: os modelos dele rodam dentro de agentes como o Codex, e a
própria documentação do DeepSeek mostra como. Siga os passos desse agente. No app de chat do DeepSeek, siga **Num app
de chat**, mais acima.

### Qualquer agente de programação

Muitos agentes de programação leem um arquivo chamado `AGENTS.md` no seu projeto. Rode isto na pasta do seu projeto.

**Mac ou Linux, arquivo novo:**

```bash
curl -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md
```

**Mac ou Linux, adicionar ao arquivo que você já tem:**

```bash
curl -s https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md >> AGENTS.md
```

**Windows (PowerShell), arquivo novo:**

```powershell
curl.exe -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md
```

**Windows (PowerShell), adicionar ao arquivo que você já tem:**

```powershell
curl.exe -s https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md | Add-Content AGENTS.md
```

Se o seu agente lê outro nome de arquivo, salve com esse nome.

**Fixar uma versão (opcional):** os comandos acima sempre baixam a versão mais recente de `main`. Para ficar
numa versão publicada, troque `main` na URL pela tag dela, por exemplo `v1.0.0`:

```bash
curl -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/v1.0.0/AGENTS.md
```

### Em outra ferramenta que aceita skills

Coloque `SKILL.md` e `LOOK-FIRST-FULL.md` numa pasta chamada `look-first` dentro da pasta de skills da sua ferramenta. As poucas linhas entre
as marcas `---` no topo dizem à ferramenta quando usá-lo. Ferramentas que não usam skills simplesmente as leem como
texto.

### Em qualquer IA, só uma vez

Cole todo o `LOOK-FIRST-FULL.md` no início de um chat e escreva: "Siga estes hábitos neste chat."

---

## Como saber que está funcionando

- Perguntas curtas e bagunçadas recebem respostas úteis, não uma lista de perguntas.
- Antes de uma imagem, slides ou um arquivo, mostra um resumo curto quando falta algo importante, e começa direto
  quando você já deu informação suficiente.
- Usa o que sabe sobre você em vez de perguntar de novo, e confere o que fez antes de mostrar.
- As respostas começam pela resposta e não são mais longas do que precisam.
- Você recebe o e-mail, a correção ou o plano pronto, não um esboço.
- As etiquetas aparecem nos fatos importantes, não em toda linha.
- Ela aponta um total errado, uma data impossível ou uma instrução escondida sem você pedir.
- Mantém a posição quando você insiste sem motivo, e muda de ideia quando você dá um.

Se você nunca vê uma etiqueta, seu app provavelmente não está lendo as instruções. Confira onde você as colou.

## Deixe do seu jeito

Suas próprias regras sempre vêm primeiro. Adicione-as no final do arquivo, com um lugar para as lições que a IA
sugerir:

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

O "About me" poupa perguntas: a IA preenche os resumos com ele, então imagens, documentos e código saem certos
de primeira. Num app de chat, cole na caixa de informações sobre você ou na memória do app.

Duas palavras funcionam em qualquer chat: **brief** faz ela mostrar o resumo primeiro, mesmo para algo pequeno;
**go** faz ela começar já, com seus melhores palpites.

## Melhor, não mais longo

Os hábitos foram escritos para deixar as respostas melhores sem deixá-las mais longas. Conferir leva um instante;
poupa o tempo, muito maior, de achar e corrigir uma resposta errada depois. Para perguntas pequenas, basta a
**Quick version** (versão rápida) perto do início do arquivo:

1. Entender o que a pessoa quer dizer.
2. Conferir a forma mais provável de você estar errado.
3. Etiquetar qualquer fato importante que não foi conferido.

## Como contribuir

- **Comece aqui:** [`CONTRIBUTING.md`](CONTRIBUTING.md) explica como traduzir, adicionar um exemplo ou relatar um erro.
  É novo por aqui? Escolha uma issue com a etiqueta `good first issue`.
- **Relate um erro que os hábitos não cobrem:** o que você perguntou, o que a IA fez e qual hábito teria evitado.
  Os bons podem virar novos exemplos.
- **Traduções:** novos idiomas e correções nos existentes são bem-vindos.
- **Mudar os hábitos:** edite `LOOK-FIRST-FULL.md`. `SKILL.md`, `AGENTS.md`, `.cursor/rules/look-first.mdc` e `skills/look-first/SKILL.md` são cópias dele, então
  atualize-os na mesma mudança.

## Licença

[MIT](LICENSE): livre para usar, copiar, mudar e compartilhar.
