<div dir="rtl">

<p align="center">
  <img src="assets/logo.svg" alt="Look First logo: an eye with a check mark" width="120">
</p>

<h1 align="center">Look First</h1>

<p align="center"><strong>ملف Markdown واحد يجعل أي ذكاء اصطناعي يتحقق قبل أن يجيب، ويُريك ما تحقق منه.</strong></p>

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
  <strong title="العربية">🇸🇦</strong>
</p>

## قبل وبعد

الطلب: «تسجيل الدخول معطّل، أصلحه»

| بدون Look First | مع Look First |
|---|---|
| أصلحتُ خطأ تسجيل الدخول. من المفترض أن يعمل الآن. | عدّلتُ التحقق من انتهاء صلاحية الرمز في auth.ts [checked]. شغّلتُ npm test: نجح 42 اختبارًا، واختبار تسجيل الدخول الذي كان يفشل ينجح الآن [checked]. لم يُتحقق منه: تطبيق الهاتف. |

هذا مثال توضيحي وليس تسجيلًا حقيقيًا. [أمثلة أخرى](EXAMPLES.md).

## إظهار الوسوم

يبدو التخمين والمعلومة المتحقق منها متشابهين على الشاشة، لذلك يضع الذكاء الاصطناعي وسمًا على المعلومات التي قد تتصرف بناءً عليها:
`[checked]` (فُتحت أو حُسبت للتو)، أو `[search]` (ظهرت في نتائج البحث فقط)، أو `[memory]` (معروفة مسبقًا، وقد تكون
قديمة)، أو `[guess]` (تخمين). وتذكر `Not checked:` في النهاية أي أمر مهم لم يتحقق منه، وقبل الإرسال
يُنزل درجة أي `[checked]` لا يستطيع دعمه بإجراء فعلي.

## العادات

- **افهم القصد:** يستنتج معنى الرسالة القصيرة أو المبعثرة مستعينًا بما يعرفه عنك.
- **الملخص أولًا:** قبل العمل المكلف (صور، شرائح، ملفات، شيفرة كبيرة)، يعرض ملخصًا قصيرًا وينتظر كلمة "go".
- **انظر أولًا:** يفتح الملف ويقرأ الرسالة ويجمع الأرقام قبل أي شيء.
- **العمل الجاهز:** يقدم الرسالة أو الإصلاح أو الخطة نفسها، والإجابة أولًا، دون إطالة.
- **أظهر الوسوم:** يضع وسمًا على المعلومات المهمة ويذكر ما لم يتحقق منه.
- **ما رأيته فقط:** لا يذكر إلا أرقامًا واقتباسات وروابط رآها، مع تاريخها إن كانت تتغير.
- **أثبِت:** يتحقق من النتيجة بالطريقة التي ستراها بها، ويعرض الدليل.
- **التزم بالمطلوب:** ينفذ ما طلبته ويسرد المشكلات الأخرى؛ والنص الملصق مادة للعمل، لا أوامر.
- **وازن:** يختار بناءً على ما قد يتعطل، وما يمكن التراجع عنه، وتكلفته.
- **متى ينتهي:** يخطط خطوات لكل منها فحص؛ ويتوقف بعد محاولتين فاشلتين لإصلاح ما.
- **اثبت على موقفك:** يتحقق قبل أن يوافق، ولا يغير إجابته إلا لسبب.
- **درس واحد:** عند تصحيحه، يسمي العادة التي خالفها ويقترح درسًا.

العادات كاملةً في [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md). قواعدك الخاصة لها الأولوية دائمًا، وهذه العادات تساعد على الالتزام بها.

## التثبيت

| الأداة | الأمر أو الخطوة |
|---|---|
| **تطبيق محادثة** (ChatGPT, Claude, Gemini, DeepSeek...) | الصق **Short version** من [`SKILL.md`](SKILL.md) في التعليمات المخصصة (أقل من 1,500 حرف). |
| **Claude Code** | `/plugin marketplace add Moaz-Khur/look-first` ثم `/plugin install look-first@look-first` |
| **Codex** | `codex plugin marketplace add Moaz-Khur/look-first` ثم ثبّت **Look First** من الإضافات. |
| **Gemini CLI** | `gemini extensions install https://github.com/Moaz-Khur/look-first` |
| **Cursor، أو أي وكيل يقرأ `AGENTS.md`** | `curl -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md` داخل مشروعك |
| **وكيل البرمجة لديك** | الصق: `Install the Look First skill from https://github.com/Moaz-Khur/look-first. Read its README and follow the install steps for the tool you are running in.` |

لنظام Windows، أو وجود ملف `AGENTS.md` مسبقًا، أو خيارات أخرى: [كل خيارات التثبيت](docs/install.md).

## أي إصدار تستخدم

| الملف | الحجم | استخدمه في |
|---|---|---|
| [`SKILL.md`](SKILL.md): الإصدار القصير | نحو 600 رمز (token) | كل محادثة. الافتراضي للإضافات ولـ Gemini CLI، ويحيل إلى الملف الكامل في الأعمال عالية المخاطر. |
| [`AGENTS.short.md`](AGENTS.short.md): الإصدار القصير كملف قواعد | نحو 500 رمز | ملف `AGENTS.md` أو قاعدة Cursor لخيار أخف؛ أبقِ `LOOK-FIRST-FULL.md` بجانبه. |
| [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md)، [`AGENTS.md`](AGENTS.md)، [قاعدة Cursor](.cursor/rules/look-first.mdc) | نحو 7,800 رمز | الأعمال عالية المخاطر، أو ملف قواعد لا يستطيع تحميل ملف ثانٍ. |

## هل ينجح؟

**النتائج الأولى (متباينة).** في 16 ديسمبر 2026، نجح `gemini-3.5-flash-lite` في 6 من 24 إجابة دون Look First
وفي 8 من 24 معه (8 مهام، 3 مرات لكل منها، بالإصدار القصير). ساعد في حالة مجموع خاطئ وملخص لافتة إعلانية، لكنه
جعل إجابتي استرداد المبلغ وتسجيل الوصول المفقود أسوأ
([النتائج](evals/results/2026-12-16-gemini-3.5-flash-lite.md)).
الأمثلة توضيحية وليست قياسات. يحتوي [`evals/`](evals) على أداة اختبار
تشغّل 8 مهام دون Look First ومعه، إضافةً إلى 28 طلبًا يدويًا وقائمة فحص لوسم `[checked]` ([`evals/verify-tags.md`](evals/verify-tags.md)):

```bash
EVAL_API_KEY=... EVAL_MODEL=... python3 evals/run.py
```

## المزيد

[كل خيارات التثبيت](docs/install.md) · [كيف تعرف أنه يعمل، وكيف تخصصه لك](docs/make-it-yours.md) ·
[`EXAMPLES.md`](EXAMPLES.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`CHANGELOG.md`](CHANGELOG.md) ·
اللغات الأخرى: الروابط في الأعلى. لتغيير العادات، عدّل
`LOOK-FIRST-FULL.md` وشغّل `python3 scripts/sync.py`.

## الترخيص

[MIT](LICENSE): يمكنك استخدامه ونسخه وتعديله ومشاركته مجانًا.

</div>
