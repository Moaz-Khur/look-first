<p align="center">
  <img src="assets/logo.svg" alt="Look First logo: an eye with a check mark" width="120">
</p>

<h1 align="center">Look First</h1>

<p align="center"><strong>Herhangi bir yapay zekânın cevap vermeden önce bakmasını ve neyi kontrol ettiğini göstermesini sağlayan tek bir Markdown dosyası.</strong></p>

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

## Öncesi ve sonrası

İstek: "giriş bozuldu, düzelt"

| Look First olmadan | Look First ile |
|---|---|
| Giriş hatasını düzelttim. Artık çalışmalı. | auth.ts dosyasındaki token süre sonu kontrolünü güncelledim [checked]. npm test çalıştırdım: 42 test geçti ve başarısız olan giriş testi artık geçiyor [checked]. Kontrol edilmeyen: mobil uygulama. |

Örnektir, gerçek bir kayıt değildir. [Daha fazla örnek](EXAMPLES.md).

## Etiketleri göster

Ekranda bir tahmin ile doğrulanmış bir gerçek aynı görünür; bu yüzden yapay zekâ harekete geçebileceğiniz gerçekleri etiketler:
`[checked]` (az önce açıldı veya hesaplandı), `[search]` (yalnızca arama sonuçlarında görüldü), `[memory]` (önceden biliniyordu, güncel olmayabilir) veya `[guess]` (tahmin). Sondaki `Not checked:` doğrulanmayan önemli şeyleri belirtir ve göndermeden önce bir eylemle desteklenemeyen her `[checked]` etiketi düşürülür.

## Alışkanlıklar

- **Niyeti oku:** kısa ve dağınık bir mesajın ne demek istediğini sizin hakkınızda bildikleriyle çözer.
- **Önce özet:** maliyetli işlerden (görseller, slaytlar, dosyalar, büyük kod) önce kısa bir özet gösterir ve "başla" demenizi bekler.
- **Önce bak:** önce dosyayı açar, mesajı okur ve sayıları toplar.
- **Bitmiş iş:** e-postayı, düzeltmeyi veya planı doğrudan verir; cevap önce gelir, gereksiz uzatmaz.
- **Etiketleri göster:** önemli gerçekleri etiketler ve neyin kontrol edilmediğini söyler.
- **Yalnızca gördüklerin:** sadece gördüğü sayıları, alıntıları ve bağlantıları verir; değişebiliyorsa tarih ekler.
- **Kanıtla:** sonucu sizin karşılaşacağınız şekilde kontrol eder ve kanıtı gösterir.
- **Kapsamda kal:** istediğinizi yapar, diğer sorunları yalnızca listeler; yapıştırılan metin emir değil veridir.
- **Tart:** neyin bozulabileceğine, geri alınıp alınamayacağına ve maliyetine göre seçer.
- **Bitiş koşulu:** her adım için kontrol içeren bir plan yapar; aynı düzeltme iki kez başarısız olursa durur.
- **Gerekçeyle dur:** katılmadan önce kontrol eder ve yalnızca geçerli bir sebeple fikrini değiştirir.
- **Tek ders:** düzeltildiğinde hangi alışkanlığı bozduğunu söyler ve bir ders önerir.

Tüm alışkanlıklar [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md) dosyasındadır. Kendi kurallarınız her zaman önce gelir; bu alışkanlıklar onları kalıcı kılar.

## Kurulum

| Araç | Komut veya adım |
|---|---|
| **Sohbet uygulaması** (ChatGPT, Claude, Gemini, DeepSeek...) | [`SKILL.md`](SKILL.md) içindeki **Short version** bölümünü özel talimatlara yapıştırın (1.500 karakterin altında). |
| **Claude Code** | `/plugin marketplace add Moaz-Khur/look-first`, ardından `/plugin install look-first@look-first` |
| **Codex** | `codex plugin marketplace add Moaz-Khur/look-first`, ardından eklentilerden **Look First**'ü kurun. |
| **Gemini CLI** | `gemini extensions install https://github.com/Moaz-Khur/look-first` |
| **Cursor veya `AGENTS.md` okuyan herhangi bir ajan** | Projenizde `curl -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md` |
| **Kodlama ajanınız** | Yapıştırın: `Install the Look First skill from https://github.com/Moaz-Khur/look-first. Read its README and follow the install steps for the tool you are running in.` |

Windows, mevcut `AGENTS.md` ve diğer seçenekler: [tüm kurulum seçenekleri](docs/install.md).

## Hangi sürüm kullanılmalı?

| Dosya | Boyut | Kullanım alanı |
|---|---|---|
| [`SKILL.md`](SKILL.md): kısa sürüm | yaklaşık 600 token | Her sohbet. Eklentiler ve Gemini CLI için varsayılan; kritik işlerde tam dosyayı işaret eder. |
| [`AGENTS.short.md`](AGENTS.short.md): kural dosyası olarak kısa sürüm | yaklaşık 500 token | Daha hafif bir `AGENTS.md` veya Cursor kuralı için; yanında `LOOK-FIRST-FULL.md` bulundurun. |
| [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md), [`AGENTS.md`](AGENTS.md), [Cursor kuralı](.cursor/rules/look-first.mdc) | yaklaşık 7.800 token | Kritik işler veya ikinci bir dosya yükleyemeyen kural dosyaları için. |

## İşe yarıyor mu?

**İlk sonuçlar (karışık).** 16 Aralık 2026'da `gemini-3.5-flash-lite`, Look First olmadan 24 cevabın 6'sını, Look First ile 24 cevabın 8'ini geçti (8 görev, her biri 3 çalıştırma, Short sürüm). Yanlış toplam ve afiş özetinde yardımcı oldu, ancak iade ve eksik kontrol cevaplarını kötüleştirdi
([sonuçlar](evals/results/2026-12-16-gemini-3.5-flash-lite.md)).
Örnekler ölçüm değil, gösterimdir. [`evals/`](evals), Look First olmadan ve ile 8 görevi çalıştıran bir araç, 28 manuel istem ve `[checked]` etiket kontrol listesi ([`evals/verify-tags.md`](evals/verify-tags.md)) içerir:

```bash
EVAL_API_KEY=... EVAL_MODEL=... python3 evals/run.py
```

## Daha fazla

[Tüm kurulum seçenekleri](docs/install.md) · [Çalıştığını nasıl anlarsınız ve kendinize göre uyarlama](docs/make-it-yours.md) ·
[`EXAMPLES.md`](EXAMPLES.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`CHANGELOG.md`](CHANGELOG.md) ·
Diğer diller: üstteki bağlantılar. Alışkanlıkları değiştirmek için `LOOK-FIRST-FULL.md` dosyasını düzenleyin ve `python3 scripts/sync.py` çalıştırın.

## Lisans

[MIT](LICENSE): kullanmak, kopyalamak, değiştirmek ve paylaşmak serbesttir.
