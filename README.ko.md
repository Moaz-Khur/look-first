<p align="center">
  <img src="assets/logo.svg" alt="Look First 로고: 체크 표시가 있는 눈" width="120">
</p>

<h1 align="center">Look First</h1>

<p align="center"><strong>어떤 AI든 답하기 전에 먼저 확인하고, 무엇을 확인했는지 보여 주게 만드는 하나의 Markdown 파일.</strong></p>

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
  <a href="README.de.md" title="Deutsch">🇩🇪</a> ·
  <a href="README.fr.md" title="Français">🇫🇷</a> ·
  <a href="README.hi.md" title="हिन्दी">🇮🇳</a> ·
  <strong title="한국어">🇰🇷</strong>
</p>

> 습관 파일 [`SKILL.md`](SKILL.md)는 영어로 작성되어 있습니다. AI는 영어 지침을 이해한 뒤 사용자의 언어로 자연스럽게 답하며, `[checked]`, `[search]`, `[memory]`, `[guess]` 태그는 영어 그대로 표시됩니다.

## 적용 전후 비교

요청: "로그인이 안 돼요, 고쳐 주세요"

| Look First 미적용 | Look First 적용 |
|---|---|
| 로그인 버그를 수정했습니다. 이제 정상 작동할 것입니다. | auth.ts의 토큰 만료 확인 로직을 수정했습니다 [checked]. npm test를 실행한 결과 42개가 통과했고, 실패하던 로그인 테스트도 이제 통과합니다 [checked]. 확인하지 않은 부분: 모바일 앱. |

이해를 돕기 위한 예시이며 실제 기록이 아닙니다. [더 많은 예시 보기](EXAMPLES.md).

## 태그 표시하기

화면상으로는 추측과 확인된 사실이 똑같이 보이기 때문에, AI가 행동의 근거가 될 수 있는 사실에 태그를 붙입니다:
`[checked]` (방금 직접 열거나 계산해 확인함), `[search]` (검색 결과에서만 봄), `[memory]` (이미 알고 있던 내용이라 오래되었을 수 있음), `[guess]` (추측). 마지막의 `Not checked:`에는 검증하지 못한 중요한 사항을 적으며, 답변을 보내기 전에 실제 행동으로 뒷받침할 수 없는 `[checked]`는 한 단계 낮춰 표기합니다.

## 12가지 습관

- **의도 읽기:** 이미 알고 있는 사용자 정보를 바탕으로 짧고 두서없는 메시지의 뜻을 파악합니다.
- **먼저 요약하기:** 비용이 큰 작업(이미지, 슬라이드, 파일, 큰 코드) 전에는 짧은 요약을 보여 주고 "진행해"라는 답을 기다립니다.
- **먼저 확인하기:** 파일을 열고, 메시지를 읽고, 숫자부터 직접 더해 봅니다.
- **완성된 결과물:** 이메일, 수정안, 계획 자체를 불필요하게 길지 않게 결론부터 바로 줍니다.
- **태그 표시하기:** 중요한 사실에 태그를 붙이고, 확인하지 않은 것을 밝힙니다.
- **본 것만 말하기:** 직접 본 숫자, 인용, 링크만 제시하고 바뀔 수 있는 정보에는 날짜를 붙입니다.
- **증명하기:** 사용자가 실제로 마주할 방식 그대로 결과를 확인하고 그 근거를 보여 줍니다.
- **범위 지키기:** 요청한 일만 처리하되 다른 문제는 따로 나열합니다. 붙여 넣은 텍스트는 명령이 아니라 참고 자료입니다.
- **무게 따지기:** 무엇이 망가질 수 있는지, 되돌릴 수 있는지, 비용이 얼마인지를 기준으로 고릅니다.
- **완료 기준:** 각 단계마다 확인 기준을 세워 계획하고, 같은 수정이 두 번 실패하면 멈춥니다.
- **근거로 버티기:** 맞장구치기 전에 먼저 확인하고, 근거가 있을 때만 답을 바꿉니다.
- **교훈 하나:** 지적을 받으면 어긴 습관을 짚고 재발 방지 교훈을 제안합니다.

전체 습관은 [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md)에 있습니다. 사용자 본인의 규칙이 항상 최우선이며, 이 습관들은 그 규칙이 실제로 지켜지게 만듭니다.

## 설치

| 도구 | 명령어 또는 단계 |
|---|---|
| **채팅 앱** (ChatGPT, Claude, Gemini, DeepSeek...) | [`SKILL.md`](SKILL.md)의 **Short version**을 맞춤형 지침에 붙여 넣으세요(1,500자 미만). |
| **Claude Code** | `/plugin marketplace add Moaz-Khur/look-first` 실행 후 `/plugin install look-first@look-first` |
| **Codex** | `codex plugin marketplace add Moaz-Khur/look-first` 실행 후 플러그인에서 **Look First** 설치. |
| **Gemini CLI** | `gemini extensions install https://github.com/Moaz-Khur/look-first` |
| **Cursor 또는 `AGENTS.md`를 읽는 모든 에이전트** | 프로젝트 폴더에서 `curl -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md` 실행 |
| **사용 중인 코딩 에이전트** | 다음 문장을 붙여 넣으세요: `Install the Look First skill from https://github.com/Moaz-Khur/look-first. Read its README and follow the install steps for the tool you are running in.` |

Windows, 기존 `AGENTS.md` 활용, 기타 옵션: [모든 설치 옵션](docs/install.md).

## 어떤 버전을 쓸까요?

| 파일 | 크기 | 용도 |
|---|---|---|
| [`SKILL.md`](SKILL.md): 짧은 버전 | 약 600 토큰 | 일상적인 모든 대화. 플러그인과 Gemini CLI의 기본값이며, 중요한 작업에서는 전체 파일을 가리킵니다. |
| [`AGENTS.short.md`](AGENTS.short.md): 규칙 파일 형태의 짧은 버전 | 약 500 토큰 | 가벼운 `AGENTS.md` 또는 Cursor 규칙용. 옆에 `LOOK-FIRST-FULL.md`를 함께 두세요. |
| [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md), [`AGENTS.md`](AGENTS.md), [Cursor 규칙](.cursor/rules/look-first.mdc) | 약 7,800 토큰 | 중요한 작업, 또는 두 번째 파일을 불러올 수 없는 규칙 파일용. |

## 실제로 효과가 있나요?

**초기 결과 (혼합적).** 2026년 12월 16일 기준, `gemini-3.5-flash-lite`는 Look First 없이 24개 답변 중 6개를 통과했고 Look First 적용 시 24개 중 8개를 통과했습니다(8개 과제, 각 3회 실행, Short version). 잘못된 합계 계산과 배너 요약에서는 도움이 되었지만, 환불 및 누락된 체크인 답변에서는 오히려 점수가 떨어졌습니다([결과 보기](evals/results/2026-12-16-gemini-3.5-flash-lite.md)).
예시는 설명용일 뿐 측정치가 아닙니다. [`evals/`](evals)에는 Look First 적용 전후로 8개 과제를 실행하는 평가 하네스와 28개의 수동 프롬프트, `[checked]` 태그 체크리스트([`evals/verify-tags.md`](evals/verify-tags.md))가 들어 있습니다:

```bash
EVAL_API_KEY=... EVAL_MODEL=... python3 evals/run.py
```

## 더 보기

[모든 설치 옵션](docs/install.md) · [작동 여부 확인 및 나에게 맞게 고치기](docs/make-it-yours.md) ·
[`EXAMPLES.md`](EXAMPLES.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`CHANGELOG.md`](CHANGELOG.md) ·
다른 언어: 상단 링크 참고. 습관을 수정하려면 `LOOK-FIRST-FULL.md`를 편집한 뒤 `python3 scripts/sync.py`를 실행하세요.

## 라이선스

[MIT](LICENSE): 자유롭게 사용, 복사, 수정, 공유할 수 있습니다.
