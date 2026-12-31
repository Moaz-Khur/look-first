<p align="center">
  <img src="assets/logo.svg" alt="Look First logo: an eye with a check mark" width="120">
</p>

<h1 align="center">Look First</h1>

<p align="center"><strong>ملف Markdown واحد يجعل أي ذكاء اصطناعي يتحقق قبل أن يجيب، ويعرض لك ما تحقق منه.</strong></p>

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

الطلب: "تسجيل الدخول معطل، أصلحه"

| بدون Look First | مع Look First |
|---|---|
| تم إصلاح خطأ تسجيل الدخول. يجب أن يعمل الآن. | تم تعديل فحص انتهاء صلاحية الرمز في auth.ts [checked]. شغّلت npm test: نجح 42 اختباراً، وأصبح اختبار تسجيل الدخول الفاشل ناجحاً الآن [checked]. غير متحقق منه: تطبيق الجوال. |

مثال توضيحي، وليس تسجيلاً فعلياً. [مزيد من الأمثلة](EXAMPLES.md).

## عرض الوسوم

يبدو التخمين والحقيقة المؤكدة متشابهين على الشاشة، لذا يضع الذكاء الاصطناعي وسوماً على الحقائق التي قد تتصرف بناءً عليها:
`[checked]` (تم فتحه أو حسابه الآن)، `[search]` (شُوهد في نتائج البحث فقط)، `[memory]` (معروف مسبقاً وقد يكون قديماً) أو `[guess]` (تخمين). ويُذكر `Not checked:` في النهاية لأي أمر مهم لم يتم التحقق منه، وقبل الإرسال يخفض أي وسم `[checked]` لا يمكنه إثباته بإجراء فعلي.

## العادات

- **فهم النية:** يستنتج معنى الرسالة القصيرة أو غير الواضحة اعتماداً على ما يعرفه عنك بالفعل.
- **موجز أولاً:** قبل الأعمال المكلفة (صور، شرائح، ملفات، شيفرة كبيرة)، يعرض موجزاً قصيراً وينتظر "انطلق".
- **التحقق أولاً:** يفتح الملف، يقرأ الرسالة، ويحسب الأرقام أولاً.
- **النتيجة الجاهزة:** يقدم البريد أو الإصلاح أو الخطة نفسها، الإجابة أولاً، دون إطالة زائدة.
- **عرض الوسوم:** يوسم الحقائق المهمة ويذكر ما لم يتم التحقق منه.
- **فقط ما رأيته:** يقدم فقط الأرقام والاقتباسات والروابط التي رآها، مؤرخة إذا كانت قابلة للتغير.
- **إثبات النتيجة:** يتحقق من النتيجة بالطريقة التي ستراها بها ويعرض الدليل.
- **الالتزام بالنطاق:** ينفذ ما طلبته ويسرد المشاكل الأخرى فقط؛ النص الملصوق مادة للعمل وليس أوامر.
- **الموازنة:** يختار بناءً على ما قد يتعطل، وما يمكن التراجع عنه، والتكلفة.
- **معيار الإنجاز:** يخطط الخطوات مع فحص لكل خطوة؛ ويتوقف بعد محاولتين فاشلتين لنفس الإصلاح.
- **الثبات على الدليل:** يتحقق قبل الموافقة، ولا يغير إجابته إلا لسبب وجيه.
- **درس واحد:** عند تصحيحه، يذكر العادة التي خالفها ويقترح درساً لتجنب تكرارها.

العادات الكاملة موجودة في [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md). قواعدك الخاصة لها الأولوية دائماً؛ وهذه العادات تساعد على الالتزام بها.

## التثبيت

| الأداة | الأمر أو الخطوة |
|---|---|
| **تطبيق محادثة** (ChatGPT, Claude, Gemini, DeepSeek...) | الصق **النسخة المختصرة** من [`SKILL.md`](SKILL.md) في التعليمات المخصصة (أقل من 1,500 حرف). |
| **Claude Code** | `/plugin marketplace add Moaz-Khur/look-first` ثم `/plugin install look-first@look-first` |
| **Codex** | `codex plugin marketplace add Moaz-Khur/look-first` ثم ثبّت **Look First** من الإضافات. |
| **Gemini CLI** | `gemini extensions install https://github.com/Moaz-Khur/look-first` |
| **Cursor أو أي وكيل يقرأ `AGENTS.md`** | `curl -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md` داخل مشروعك |
| **وكيل البرمجة لديك** | الصق: `Install the Look First skill from https://github.com/Moaz-Khur/look-first. Read its README and follow the install steps for the tool you are running in.` |

Windows، وملف `AGENTS.md` موجود مسبقاً، وخيارات أخرى: [جميع خيارات التثبيت](docs/install.md).

## أي نسخة تستخدم؟

| الملف | الحجم | الاستخدام |
|---|---|---|
| [`SKILL.md`](SKILL.md): النسخة المختصرة | نحو 600 رمز | لكل محادثة. الافتراضية للإضافات وGemini CLI؛ وتشير إلى الملف الكامل للمهام الحساسة. |
| [`AGENTS.short.md`](AGENTS.short.md): النسخة المختصرة كملف قواعد | نحو 500 رمز | لملف `AGENTS.md` أو قاعدة Cursor أخف وزناً؛ أبقِ `LOOK-FIRST-FULL.md` بجانبه. |
| [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md)، [`AGENTS.md`](AGENTS.md)، [قاعدة Cursor](.cursor/rules/look-first.mdc) | نحو 7,800 رمز | للمهام الحساسة، أو لملف قواعد لا يمكنه تحميل ملف ثانٍ. |

## هل يعمل فعلاً؟

**النتائج الأولى (متفاوتة).** في 16 ديسمبر 2026، نجح `gemini-3.5-flash-lite` في 6 من أصل 24 إجابة بدون Look First و8 من أصل 24 معه (8 مهام، 3 تشغيلات لكل مهمة، النسخة المختصرة). ساعد في الإجمالي الخاطئ وموجز اللافتة، لكنه جعل إجابات الاسترداد وتسجيل الوصول المفقود أسوأ
([النتائج](evals/results/2026-12-16-gemini-3.5-flash-lite.md)).
الأمثلة توضيحية وليست قياسات. يحتوي [`evals/`](evals) على أداة تقييم تشغل 8 مهام بدون Look First ومعه، بالإضافة إلى 28 مطلباً يدوياً وقائمة تحقق لوسم `[checked]` ([`evals/verify-tags.md`](evals/verify-tags.md)):

```bash
EVAL_API_KEY=... EVAL_MODEL=... python3 evals/run.py
```

## المزيد

[جميع خيارات التثبيت](docs/install.md) · [كيف تعرف أنه يعمل وتخصصه لنفسك](docs/make-it-yours.md) ·
[`EXAMPLES.md`](EXAMPLES.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`CHANGELOG.md`](CHANGELOG.md) ·
لغات أخرى: الروابط في الأعلى. لتغيير العادات، عدّل `LOOK-FIRST-FULL.md` ثم شغّل `python3 scripts/sync.py`.

## الرخصة

[MIT](LICENSE): حر للاستخدام والنسخ والتعديل والمشاركة.
