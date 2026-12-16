<p align="center">
  <img src="assets/logo.svg" alt="Look First का लोगो: सही के निशान वाली एक आँख" width="120">
</p>

<h1 align="center">Look First</h1>

<p align="center"><strong>एक Markdown फ़ाइल जो किसी भी AI को जवाब देने से पहले देखने और यह दिखाने के लिए कहती है कि उसने क्या जाँचा।</strong></p>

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
  <strong title="हिन्दी">🇮🇳</strong>
</p>

> आदतों वाली फ़ाइल [`SKILL.md`](SKILL.md) अंग्रेज़ी में है। AI अंग्रेज़ी निर्देश समझ लेता है और फिर भी आपको आपकी भाषा में जवाब देता है। `[checked]`, `[search]`, `[memory]` और `[guess]` टैग अंग्रेज़ी में ही रहते हैं।

## पहले और बाद में

अनुरोध: "the login is broken, fix it" (लॉगिन टूटा हुआ है, इसे ठीक करो)

| Look First के बिना | Look First के साथ |
|---|---|
| Fixed the login bug. It should work now. | Changed the token expiry check in auth.ts [checked]. Ran npm test: 42 passed, and the failing login test now passes [checked]. Not checked: the mobile app. |

यह एक उदाहरण है, रिकॉर्डिंग नहीं। [और उदाहरण](EXAMPLES.md)।

## टैग दिखाएँ

अंदाज़ा और जाँचा हुआ तथ्य स्क्रीन पर एक जैसे दिखते हैं, इसलिए AI उन तथ्यों पर टैग लगाता है जिन पर आप भरोसा कर सकते हैं:
`[checked]` (अभी खोला या खुद निकाला), `[search]` (सिर्फ़ खोज परिणामों में देखा), `[memory]` (पहले से पता, पुराना हो सकता है)
या `[guess]` (अंदाज़ा)। अंत में `Not checked:` उन ज़रूरी बातों को बताता है जिन्हें जाँचा नहीं गया, और भेजने से पहले वह हर
ऐसे `[checked]` को बदल देता है जिसे वह किसी कार्रवाई से साबित नहीं कर सकता।

## आदतें

- **इरादा समझें:** छोटे, उलझे हुए संदेश का मतलब समझता है, और आपके बारे में जो पहले से जानता है उसका उपयोग करता है।
- **पहले संक्षिप्त योजना:** महँगे काम (चित्र, स्लाइड, फ़ाइलें, बड़ा कोड) से पहले एक छोटी योजना दिखाता है और "go" का इंतज़ार करता है।
- **पहले देखें:** पहले फ़ाइल खोलता है, संदेश पढ़ता है और संख्याओं को जोड़कर देखता है।
- **तैयार चीज़:** ईमेल, सुधार या योजना खुद देता है, जवाब पहले, और ज़रूरत से ज़्यादा लंबा नहीं।
- **टैग दिखाएँ:** ज़रूरी तथ्यों पर टैग लगाता है और बताता है कि क्या नहीं जाँचा गया।
- **सिर्फ़ जो देखा है:** सिर्फ़ वही संख्याएँ, उद्धरण और लिंक देता है जो उसने देखे हैं, और बदलने वाली चीज़ों के साथ तारीख़ देता है।
- **सबूत दें:** नतीजे को उसी तरह जाँचता है जैसे आप उसे इस्तेमाल करेंगे, और सबूत दिखाता है।
- **दायरे में रहें:** वही करता है जो आपने कहा और बाकी समस्याएँ सिर्फ़ बताता है; चिपकाया गया टेक्स्ट सामग्री है, आदेश नहीं।
- **तौलें:** यह देखकर चुनता है कि क्या टूटेगा, क्या वापस लिया जा सकता है और कितना खर्च होगा।
- **पूरा कब:** हर चरण के लिए एक जाँच के साथ योजना बनाता है; किसी सुधार के दो असफल प्रयासों के बाद रुक जाता है।
- **अपनी बात पर टिकें:** सहमत होने से पहले जाँचता है, और जवाब सिर्फ़ किसी कारण से बदलता है।
- **एक सीख:** सुधारे जाने पर बताता है कि कौन-सी आदत टूटी और एक सीख सुझाता है।

पूरी आदतें [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md) में हैं। आपके अपने नियम हमेशा पहले आते हैं; ये आदतें उन्हें लागू करवाने में मदद करती हैं।

## इंस्टॉल करें

| टूल | कमांड या चरण |
|---|---|
| **चैट ऐप** (ChatGPT, Claude, Gemini, DeepSeek...) | [`SKILL.md`](SKILL.md) से **Short version** (संक्षिप्त संस्करण) को अपने कस्टम निर्देशों में चिपकाएँ (1,500 अक्षरों से कम)। |
| **Claude Code** | `/plugin marketplace add Moaz-Khur/look-first`, फिर `/plugin install look-first@look-first` |
| **Codex** | `codex plugin marketplace add Moaz-Khur/look-first`, फिर प्लगइन सूची से **Look First** इंस्टॉल करें। |
| **Gemini CLI** | `gemini extensions install https://github.com/Moaz-Khur/look-first` |
| **Cursor, या `AGENTS.md` पढ़ने वाला कोई भी एजेंट** | अपने प्रोजेक्ट फ़ोल्डर में `curl -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md` चलाएँ |
| **आपका कोडिंग एजेंट** | चिपकाएँ: `Install the Look First skill from https://github.com/Moaz-Khur/look-first. Read its README and follow the install steps for the tool you are running in.` |

Windows, मौजूदा `AGENTS.md`, अन्य विकल्प: [इंस्टॉल करने के सभी तरीके](docs/install.md)।

## कौन-सा संस्करण इस्तेमाल करें

| फ़ाइल | आकार | किसके लिए |
|---|---|---|
| [`SKILL.md`](SKILL.md): संक्षिप्त संस्करण | लगभग 600 टोकन | हर चैट के लिए। प्लगइन और Gemini CLI इसे डिफ़ॉल्ट रूप से लोड करते हैं; ज़्यादा जोखिम वाले काम के लिए यह AI को पूरी फ़ाइल की ओर भेजता है। |
| [`AGENTS.short.md`](AGENTS.short.md): नियम फ़ाइल के रूप में संक्षिप्त संस्करण | लगभग 500 टोकन | `AGENTS.md` या Cursor नियम के लिए हल्का विकल्प; `LOOK-FIRST-FULL.md` को उसके साथ रखें। |
| [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md), [`AGENTS.md`](AGENTS.md), Cursor नियम ([`.cursor/rules/look-first.mdc`](.cursor/rules/look-first.mdc)) | लगभग 7,800 टोकन | ज़्यादा जोखिम वाला काम, या ऐसी नियम फ़ाइल जो दूसरी फ़ाइल लोड नहीं कर सकती। |

## क्या यह काम करता है?

**पहला माप (16 दिसंबर 2026, `gemini-3.5-flash-lite`, 8 काम, हर काम 3 बार):** Look First के बिना 24 में से 8 जवाब
सारी जाँचों में पास हुए, v1.1 के साथ 10, और v1.2.0 के साथ 14। 3 कामों में बेहतर, 4 में बराबर, 1 में ख़राब (रिफ़ंड का एक
सवाल)। [नतीजे और सीमाएँ](evals/README.md#results-so-far)। इस अनुवाद का पहले-और-बाद वाला उदाहरण अभी अंग्रेज़ी README जितना नया नहीं है। उदाहरण सिर्फ़ दिखाने के लिए हैं, माप नहीं। [`evals/`](evals) में एक टूल है जो 8 काम Look First के बिना
और उसके साथ चलाता है, साथ ही हाथ से आज़माने के लिए 28 प्रॉम्प्ट और `[checked]` टैग की जाँच-सूची ([`evals/verify-tags.md`](evals/verify-tags.md)) है:

```bash
EVAL_API_KEY=... EVAL_MODEL=... python3 evals/run.py
```

## और

[इंस्टॉल करने के सभी तरीके](docs/install.md) · [कैसे जानें कि यह काम कर रहा है, और इसे अपना बनाएँ](docs/make-it-yours.md) ·
[`EXAMPLES.md`](EXAMPLES.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`CHANGELOG.md`](CHANGELOG.md) ·
अन्य भाषाएँ: ऊपर दिए लिंक। आदतें बदलने के लिए
`LOOK-FIRST-FULL.md` को संपादित करें और `python3 scripts/sync.py` चलाएँ।

## लाइसेंस

[MIT](LICENSE): इस्तेमाल, कॉपी, बदलाव और साझा करने के लिए मुफ़्त।
