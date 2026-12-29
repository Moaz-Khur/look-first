<p align="center">
  <img src="assets/logo.svg" alt="Look First logosu: onay işaretli bir göz" width="120">
</p>

<h1 align="center">Look First</h1>

<p align="center"><strong>Her yapay zekânın cevap vermeden önce bakmasını ve neyi kontrol ettiğini göstermesini sağlayan tek bir Markdown dosyası.</strong></p>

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
  <strong title="Türkçe">🇹🇷</strong>
</p>

> Alışkanlıkların bulunduğu [`SKILL.md`](SKILL.md) dosyası İngilizcedir. Yapay zekâ İngilizce talimatları anlar ve sana yine kendi dilinde cevap verir. `[checked]`, `[search]`, `[memory]` ve `[guess]` etiketleri İngilizce kalır.

## Öncesi ve sonrası

İstek: "the login is broken, fix it" (giriş bozuk, düzelt)

| Look First olmadan | Look First ile |
|---|---|
| Fixed the login bug. It should work now. | Changed the token expiry check in auth.ts [checked]. Ran npm test: 42 passed, and the failing login test now passes [checked]. Not checked: the mobile app. |

Bu bir örnektir, gerçek bir konuşma kaydı değildir. [Diğer örnekler](EXAMPLES.md).

## Etiketleri göster

Bir tahmin ile kontrol edilmiş bir bilgi ekranda aynı görünür. Bu yüzden yapay zekâ, güvenip harekete geçebileceğin
bilgileri etiketler: `[checked]` (az önce açtı ya da hesapladı), `[search]` (yalnızca arama sonuçlarında gördü),
`[memory]` (zaten biliyordu, güncel olmayabilir) veya `[guess]` (tahmin). Sondaki `Not checked:` satırı, doğrulamadığı
önemli noktaları sıralar. Yapay zekâ, bir işlemle destekleyemediği her `[checked]` etiketini de göndermeden önce daha
zayıf bir etikete çevirir.

## Alışkanlıklar

- **Niyeti anla:** kısa ve dağınık bir mesajın ne demek istediğini, senin hakkında zaten bildiklerinden yararlanarak çözer.
- **Önce özet:** zahmetli işlerden (görsel, slayt, dosya, büyük kod) önce kısa bir özet gösterir ve "go" demeni bekler.
- **Önce bak:** önce dosyayı açar, mesajı okur, sayıları toplar.
- **Bitmiş işi ver:** e-postanın, düzeltmenin ya da planın kendisini verir; cevap en başta olur ve gereğinden uzun olmaz.
- **Etiketleri göster:** önemli bilgileri etiketler ve neyin kontrol edilmediğini söyler.
- **Yalnızca gördüğünü söyle:** sadece gördüğü sayıları, alıntıları ve bağlantıları verir; değişebilen bilgilere tarih ekler.
- **Kanıtla:** sonucu, senin karşına çıkacağı haliyle kontrol eder ve kanıtını gösterir.
- **Kapsamda kal:** istediğini yapar, gördüğü diğer sorunları listeler; yapıştırılan metin malzemedir, emir değildir.
- **Tart:** neyin bozulabileceğine, neyin geri alınabileceğine ve neyin kaça mal olacağına bakarak seçer.
- **Bitiş ölçütü koy:** her adımı bir kontrolle birlikte planlar; bir düzeltmenin iki denemesi de başarısız olursa durur.
- **Sözünün arkasında dur:** hak vermeden önce kontrol eder ve cevabını yalnızca bir nedeni varsa değiştirir.
- **Bir ders çıkar:** düzeltildiğinde hangi alışkanlığı bozduğunu söyler ve bir ders önerir.

Alışkanlıkların tamamı [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md) dosyasındadır. Senin kuralların her zaman önce gelir; bu alışkanlıklar onlara uyulmasını sağlar.

## Kurulum

| Araç | Komut veya adım |
|---|---|
| **Sohbet uygulaması** (ChatGPT, Claude, Gemini, DeepSeek...) | [`SKILL.md`](SKILL.md) içindeki **Short version** (kısa sürüm) bölümünü özel talimatlara yapıştır (1.500 karakterden kısa). |
| **Claude Code** | `/plugin marketplace add Moaz-Khur/look-first`, ardından `/plugin install look-first@look-first` |
| **Codex** | `codex plugin marketplace add Moaz-Khur/look-first`, ardından eklentilerden **Look First**'ü kur. |
| **Gemini CLI** | `gemini extensions install https://github.com/Moaz-Khur/look-first` |
| **Cursor veya `AGENTS.md` okuyan herhangi bir ajan** | Projende `curl -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md` |
| **Kod yazan ajanın** | Şunu yapıştır: `Install the Look First skill from https://github.com/Moaz-Khur/look-first. Read its README and follow the install steps for the tool you are running in.` |

Windows, mevcut bir `AGENTS.md` ve diğer seçenekler: [tüm kurulum seçenekleri](docs/install.md).

## Hangi sürümü kullanmalı

| Dosya | Boyut | Ne için |
|---|---|---|
| [`SKILL.md`](SKILL.md): kısa sürüm | yaklaşık 600 token | Her sohbet. Eklentilerin ve Gemini CLI'ın varsayılanıdır; önemli işler için tam dosyaya yönlendirir. |
| [`AGENTS.short.md`](AGENTS.short.md): kural dosyası olarak kısa sürüm | yaklaşık 500 token | Daha hafif bir seçenek isteyenler için `AGENTS.md` veya Cursor kuralı; `LOOK-FIRST-FULL.md` dosyasını yanında tut. |
| [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md), [`AGENTS.md`](AGENTS.md), [Cursor kuralı](.cursor/rules/look-first.mdc) | yaklaşık 7.800 token | Önemli işler veya ikinci bir dosya yükleyemeyen kural dosyaları. |

## İşe yarıyor mu?

**İlk sonuçlar (karışık).** 16 Aralık 2026'da `gemini-3.5-flash-lite`, Look First olmadan 24 cevabın 6'sında, Look First
ile 8'inde başarılı oldu (8 görev, her biri 3 kez, kısa sürüm). Yanlış bir toplamda ve bir afiş özetinde işe yaradı, ama
para iadesi ve metinde yazmayan otele giriş saati (check-in) sorularındaki cevapları kötüleştirdi
([sonuçlar](evals/results/2026-12-16-gemini-3.5-flash-lite.md)).
Örnekler yalnızca gösterim içindir, ölçüm değildir. [`evals/`](evals) klasöründe 8 görevi Look First olmadan ve Look First
ile çalıştıran bir araç, elle denenecek 28 istem ve `[checked]` etiketi için bir kontrol listesi
([`evals/verify-tags.md`](evals/verify-tags.md)) bulunur:

```bash
EVAL_API_KEY=... EVAL_MODEL=... python3 evals/run.py
```

## Daha fazlası

[Tüm kurulum seçenekleri](docs/install.md) · [Çalıştığını nasıl anlarsın, kendine nasıl uyarlarsın](docs/make-it-yours.md) ·
[`EXAMPLES.md`](EXAMPLES.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`CHANGELOG.md`](CHANGELOG.md) ·
Diğer diller: bağlantılar sayfanın başında. Alışkanlıkları değiştirmek için
`LOOK-FIRST-FULL.md` dosyasını düzenle ve `python3 scripts/sync.py` komutunu çalıştır.

## Lisans

[MIT](LICENSE): kullanmak, kopyalamak, değiştirmek ve paylaşmak serbesttir.
