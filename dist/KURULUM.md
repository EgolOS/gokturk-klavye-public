# Göktürk (Orkhon) klavye — FUTO Keyboard kurulum talimatı

Bu belge, Göktürk (Orkhon) alfabesini **FUTO Keyboard**'a bugün kavuşturan
kurulum talimatıdır: FUTO'nun **nightly** (gece derlemesi) sürümündeki *Custom Layouts*
özelliği ile `old-turkic-orkhon.yaml` dosyasını telefona eklersiniz. Kararlı
sürümde Custom Layouts **yoktur** — bu talimat yalnız nightly içindir.

Yerleşim Türkçe **F klavye** mantığıyla dizildi: parmak hafızanız F'den
taşınır, shift yoktur (Orkhon alfabesinde büyük/küçük harf yok), kalın/ince
sessiz ikilileri tek tuşta basınca kalın, uzun basınca ince verir.

## 0. İhtiyaçlar

1. **FUTO Keyboard nightly APK** — https://dl.keyboard.futo.org/nightly.apk
   (aynı dosya: https://keyboard.futo.org/nightly.apk)
2. Cihazda **Orkhon bloğunu (U+10C00–U+10C48) kapsayan bir font** — çoğu
   Android'de hazır gelir, bazılarında yoktur; §5'teki self-test'i yapın.

> **Güvenlik uyarısı (FUTO'nun resmî nightly uyarısı).** Ekran kilidiniz metin
> şifresi ise, kurulum boyunca PIN/Desen/Kaydır'a çevirin ve sistem klavyesini
> devre dışı bırakmayın. Nightly Direct Boot'ta (açılıştan sonraki ilk kilit
> açma) kararsız olabilir; şifre ekranında klavye çalışmayabilir. Kaynak:
> `docs.keyboard.futo.tech/improvements/nightly`.

## 1. Nightly'yi kurun

1. Yukarıdaki linkten APK'yı indirin ve kurun (bilinmeyen kaynak izni
   gerekebilir).
2. Nightly **otomatik güncellenmez**: kurduktan sonra FUTO ayarları →
   Help & Feedback içindeki "Check for updates manually" ile bir kez kontrol
   edin.

## 2. FUTO Keyboard'u etkinleştirin

1. Ayarlar → **Diller ve giriş** (markaya göre *Sistem → Dil ve giriş*) →
   **Klavyeler** → klavye uygulamalarını yönetme ekranını açın.
2. FUTO Keyboard'u seçip **etkinleştirin**, sonra varsayılan girdi yöntemi
   olarak seçin (Android'in istediği bildirim izinlerini verin).
3. Herhangi bir metin alanına dokunun; FUTO klavye açılıyorsa kurulum tamam.

## 3. Göktürkçe layout'unu ekleyin (Custom Layouts)

1. FUTO ayarları → **Help & Feedback** → **version koduna 8 kez dokunun** →
   ayarlar ana menüsünde **Developer Settings** belirir.
2. **Developer Settings → Custom Layouts → Create new layout**.
3. Depodaki `layout/OldTurkic/old-turkic-orkhon.yaml` dosyasının **tam metnini** editöre
   yapıştırın. Editörün altındaki test alanına dokununca canlı önizleme gelir.
4. **Kaydedin** — layout otomatik olarak etkin dillere eklenir.

> **YAML'ı olduğu gibi yapıştırın.** Elle düzenlenen YAML parse edilemezse
> klavye hata ekranı ("error" layout) gösterir; bu durumda silip olduğu gibi
> yeniden yapıştırın.
>
> Dosya bütünlüğü (opsiyonel kontrol): `layout/OldTurkic/old-turkic-orkhon.yaml`
> (6652 bayt) — `sha256: c09402349c45fb05a743d25601254f1d191b8c3f22a90e20b9e764d76a532b80`

## 4. Diller arasında geçiş

- Space tuşunun üstünde **dil adı** görünür (tek dil etkinse etiket gizlenir).
- Geçişi **dil değiştirme tuşu** yapar: FUTO ayarlarında *"Language switch
  key"* olarak geçen, küresel simgeli eyleci (`switch_language`). Tek
  dokunuşta etkin diller arasında sıradakine geçirir. Bu tuşu klavyede görmek
  için ayarlardan eyleci bir tuşa atamanız gerekir — varsayılan alt satırda
  dil tuşu **yoktur**.
- Ayarlar → Diller ekranından etkin dilleri sıralayabilir, silebilir, her
  dil için layout'u değiştirebilirsiniz.
- Not: bu layoutta **space uzun basması `⁚` verir** (kelime ayırıcı) — dil
  geçişi space uzun basmasıyla değil, yukarıdaki tuşla yapılır.

## 5. Yerleşimde ne var

- **Ünlüler** F'deki ünlü evlerinde: `e → 𐰀` (A/E), `ı → 𐰃` (I/İ),
  `o → 𐰆` (O/U), `u → 𐰇` (Ö/Ü).
- **Kalın/ince ikilileri tek tuşta:** basınca kalın, uzun basınca ince
  (ör. B: 𐰉 / 𐰋). Otomatik vokal uyumu yok — seçim manuel.
- **Kelime ayırıcı:** nokta tuşunda **⁚** (U+205A TWO DOT PUNCTUATION —
  kitabelerdeki iki nokta geleneği); space uzun basmasında da var. Başlık
  işareti **⸰** (U+2E30 RING POINT) virgül tuşunda.
- **Otomatik rakam/aksan tuşları kapalı** — uzun basmada yalnız layout'un
  koydukları çıkar.
- **Sağdan sola:** Orkhon harfleri Unicode'da RTL sınıfında; metin metin
  alanında kendi içinde ters dizilir. Karışık metinde (`abc 𐰀𐰴𐰉 abc`)
  Göktürk bölümünün görünür sırası **𐰉 𐰴 𐰀** olmalı.

## 6. Tuşlar kutu (tofu) çıkıyorsa — font

Önce self-test: `𐰀 𐰴 𐰉 ⁚` karakterlerini telefonun not uygulamasına
yapıştırın. Notta da kutuysa cihazda Orkhon fontu yoktur; notta görünüp
klavyede görünüyorsa sorun klavye/font seçimindedir.

- AOSP'nin güncel font düşüş listesi (`fallback_order.json`) Orkhon için
  `und-Orkh` girişini **NotoSansOldTurkic-Regular.ttf**'e bağlar; font
  sistemde duruyorsa harfler otomatik görünür. Üreticiler fontları
  kırpabildiğinden bu garanti değildir.
- Gerekli font: **Noto Sans Old Turkic** (SIL Open Font License) —
  https://notofonts.github.io/old-turkic (son sürüm `v2.004`). U+205A,
  U+2E30 ve U+10C00–U+10C48'i kapsar.
- Telefona indirme tek başına yetmez; Android dosyayı sistem düşüş zincirine
  otomatik eklemez. Yaygın yollar: Samsung/One UI → Ayarlar → Ekran →
  **Yazı tipi stili** (katalogda Old Turkic olmayabilir); Root/Magisk modülü
  ile `/system/fonts` içine TTF; üretici arayüzlü (ör. Good Lock) font
  uygulamaları. Sonuç üreticiye bağlıdır.
- Son çare (gelişmiş): FUTO tuş etiketlerini tema fontuyla çizer — Noto Sans
  Old Turkic latin + latin-ext de kapsadığı için Göktürkçe içeren bir FUTO
  teması ithal etmek tuşları gösterebilir; bu ayar klavyenin tamamını
  etkiler ve henüz pratikte test edilmedi.

## 7. Sorun giderme

| Belirti | Olası neden | Ne yapmalı |
| --- | --- | --- |
| Tuşlarda kutu/boşluk | Cihazda Orkhon fontu yok | §6 |
| Kaydedince "error" klavye | YAML parse hatası | YAML'ı olduğu gibi yeniden yapıştırın |
| Uzun basmada rakam/aksan çıkıyor | Layout'un bastırması çalışmıyor | bize bildirin |
| Göktürk harfinden sonra backspace yarım siliyor | Motorun surrogate davranışı | bize bildirin |

## Durum

- Layout doğrulayıcıdan geçti (42/42 karakter + yapı kontrolleri).
- Cihaz testi tamamlandı (Pixel 8a, Android 17, FUTO nightly): tofu yok,
  surrogate girişi tam karakter, backspace tek vuruşta tam siliyor, RTL akış
  doğru, kalın/ince uzun-basma çiftleri çalışıyor.
- Upstream hedefi `futo-org/futo-keyboard-layouts` deposudur; öneri issue'su
  açıldı: [futo-org/futo-keyboard-layouts #333](https://github.com/futo-org/futo-keyboard-layouts/issues/333).
  Oradan sürümle gelene kadar bu kanal (nightly + Custom Layouts) tek gerçek
  dağıtım yoludur.
