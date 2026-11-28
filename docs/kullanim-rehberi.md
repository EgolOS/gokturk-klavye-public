# Göktürk (Orkhon) klavye — kullanım rehberi

Bu rehber şu soruyu cevap verir: **telefonumda Göktürk harfleriyle nasıl yazarım?**
İki yol var: (A) layout upstream'e girdiyse resmî FUTO Keyboard üzerinden,
(B) bugün çalışan yol — FUTO **nightly** + Custom Layouts. Layout deposunun
nihai hali `layout/OldTurkic/old-turkic-orkhon.yaml`; bu rehberdeki tuş adları
o dosyayla **doğrulandı** (Task 3 nihai YAML'ı, doğrulayıcı 42/42).

## 0. Önce: ne kuruyoruz

FUTO Keyboard açık kaynaklı bir Android klavyesi. Layout'lar (yerleşimler) ayrı
bir depoda YAML olarak duruyor ve uygulamaya **sürümle birlikte gömülü** geliyor —
yani bir layout'un resmî uygulamada görünmesi için PR'ın merge edilmiş *ve* yeni
bir sürümün çıkmış olması gerekir (kaynak incelemesiyle doğrulandı).

- Kararlı sürüm: https://keyboard.futo.tech/ (indirme sayfası)
- Nightly (gece derlemesi): https://dl.keyboard.futo.org/nightly.apk
  (aynı dosya: https://keyboard.futo.org/nightly.apk)
  — ölçüm 2026-11-27: HTTP 200, ~134 MB, `last-modified: 2026-11-02`.
- Nightly **otomatik güncellenmez**: kurduktan sonra Ayarlar → Help & Feedback
  içindeki "Check for updates manually" ile bir kez kontrol edin.

> **Güvenlik uyarısı (FUTO'nun resmî nightly uyarısı).** Ekran kilidiniz metin
> şifresi ise, test boyunca PIN/Desen/Kaydır'a çevirin ve sistem klavyesini devre
> dışı bırakmayın. Nightly Direct Boot'ta (açılıştan sonraki ilk kilit açma)
> kararsız olabilir; şifre ekranında klavye çalışmayabilir. Kaynak:
> `docs.keyboard.futo.tech/improvements/nightly`.

## 1. Kurulum

1. Ayarlar → **Diller ve giriş** (markaya göre *Sistem → Dil ve giriş*) →
   **Klavyeler** → klavye uygulamalarını yönetme ekranını açın.
2. FUTO Keyboard'u seçip **etkinleştirin**, sonra varsayılan girdi yöntemi olarak
   seçin. (Android'in istediği bildirim izinlerini verin.)
3. Herhangi bir metin alanına dokunun; FUTO klavye açılıyorsa kurulum tamam.

## 2. Layout seçimi

### Yol A — resmî uygulamada dil listesi üzerinden (layout merge olduktan sonra)

1. FUTO Keyboard ayarlarını açın → **Diller** (Languages).
2. **Dil ekle** → arama kutusuna **Göktürkçe** yazın (kod: `otk`).
3. Açılan ekranda layout önizlemesine dokunun → dil listenize eklenir.

Bu ekranın nasıl çalıştığı kaynakta doğrulandı: dil listesi `mapping.yaml`
anahtarlarından geliyor, sözlük ya da ek dosya şartı yok (kaynak incelemesiyle
 doğrulandı). Göktürkçe'nin listede **okunabilir adla**
çıkması `names.yaml` kaydına bağlı; o kayıt olmadan listede düz `otk` yazar
(bkz. `docs/mapping-ekleri.md` §2).

### Yol B — bugün çalışan yol: nightly + Custom Layouts

Kararlı sürümde Custom Layouts **yok**; bu yol nightly içindir.

1. Nightly APK'yı kurun (bkz. §0 ve uyarı).
2. FUTO ayarları → **Help & Feedback** → **version koduna 8 kez dokunun** →
   ayarlar ana menüsünde **Developer Settings** belirir.
3. **Developer Settings → Custom Layouts → Create new layout**.
4. Editöre layout YAML'ının tam metnini yapıştırın. Editörün altındaki test
   alanına dokununca canlı önizleme gelir; kaydedince layout **otomatik olarak**
   etkin dillere eklenir.
5. Klavyeyi açıp dil geçiş tuşuyla Göktürkçe'ye geçin (§3).

Yapıştırılacak YAML: bu depodaki `layout/OldTurkic/old-turkic-orkhon.yaml`. **Kopyayı olduğu gibi yapıştırın** — elle düzenlenen
YAML parse edilemezse klavye hata ekranı ("error" layout) gösterir.

## 3. Diller arasında geçiş

Birden fazla dil/layout etkinleştirildiğinde:

- Space tuşunun üstünde **dil adı** görünür (tek dil etkinse etiket gizlenir).
- Geçişi **dil değiştirme tuşu** yapar: FUTO ayarlarında *"Language switch key"*
  olarak geçen, küresel simgeli eyleci (`switch_language`). Tek dokunuşta
  etkin diller arasında sıradakine geçirir; tek dil tanımlıysa klavye/dil
  seçici penceresini açar (motor: `SwitchLanguageAction.kt`,
  `Subtypes.switchToNextLanguage`). Bu tuşu klavyede görmek için ayarlardan
  eyleci bir tuşa atamanız gerekir — varsayılan alt satırda dil tuşu **yoktur**
  (`Keyboard.kt:133-143` `DefaultBottomRow`).
- Ayarlar → Diller ekranından etkin dilleri sıralayabilir, silebilir, her dil
  için layout'u değiştirebilirsiniz.

Not: bizim layout'ta **space uzun basması `⁚` verir** (kelime ayırıcı) — dil
geçişi space uzun basmasıyla değil, yukarıdaki tuşla yapılır.

## 4. Yerleşimde ne var, nasıl yazılır

Yerleşim Türkçe **F klavye** mantığıyla dizildi: parmak hafızanız F'den taşınır.
3 harf satırı + standart alt satır; **shift yok** (Orkhon alfabesinde büyük/küçük
harf yok).

- **Ünlüler** F'deki ünlü evlerinde: `e → 𐰀` (A/E), `ı → 𐰃` (I/İ),
  `o → 𐰆` (O/U), `u → 𐰇` (Ö/Ü).
- **Kalın/ince ikilileri tek tuşta:** basınca kalın, uzun basınca ince çıkar
  (ör. B: 𐰉 / 𐰋). v1'de seçim **manuel** — otomatik vokal uyumu yok.
- **Kelime ayırıcı:** nokta tuşunda **⁚** (U+205A TWO DOT PUNCTUATION —
  kitabelerdeki iki nokta geleneği). Space tuşuna uzun basmada da var.
  Başlık işareti **⸰** (U+2E30 RING POINT) virgül tuşunda.
- **Otomatik rakam/aksan tuşları kapalı** (`moreKeyMode: OnlyExplicit`) — uzun
  basmada yalnız bizim koyduklarımız çıkar.
- **Sağdan sola:** Orkhon harfleri Unicode'da RTL sınıfında; yazdığınız metin
  metin alanında kendi içinde ters dizilir. Karışık metinde
  (`abc 𐰀𐰴𐰉 abc`) Göktürk bölümünün görünür sırası **𐰉 𐰴 𐰀** olmalı;
  iki `abc` çalışması yerinde kalmalı.
- **Backspace** bir Göktürk karakterini tek vuruşta tam silmeli (yarım karakter
  kalırsa bu layout değil motor hatasıdır — bize bildirin).

Nihai tuş dağılımı için: `layout/OldTurkic/old-turkic-orkhon.yaml`.

## 5. Tuşlar kutu (tofu) çıkıyorsa — font yönlendirmesi

Göktürk harfleri **yardımcı düzlemde** (U+10C00–U+10C48). Cihazın yazı tipi
deposunda bu bloğu kapsayan bir font yoksa tuşlar kutu/boşluk gösterir. Bu
durumda **yayın durur**; çözüm kullanıcı tarafı font kurmadır (motor tarafına
font gömme kararı yok — kullanıcının kararı).

Önce durumu netleştirin: aynı karakterleri telefonun not uygulamasına yapıştırın
(`𐰀 𐰴 𐰉 ⁚`). Not uygulamasında da kutuysa cihazda font yoktur; notta görünüp
klavyede görünüyorsa sorun klavye/font seçimindedir (§5.3).

### 5.1 Önce sistemdekini deneyin

AOSP'nin font düşüş listesi `frameworks/base/data/fonts/font_fallback.xml`
dosyasından **`fallback_order.json`**'a taşındı; güncel listede Orkhon için
`und-Orkh` girişi mevcut (satır 67) ve **NotoSansOldTurkic-Regular.ttf**'e
bağlıdır; yani font dosyası sistemde duruyorsa harfler otomatik görünür.
(Güncel mekanizma kaynakta doğrulandı; dosyanın cihazdaki bağlanışı ayrıca
bakılacak.) Üreticiler yer kapmamak için fontları kırpabildiğinden bu
**garanti değildir** — cihaz bazında ölçülür.

- Samsung/One UI: Ayarlar → Ekran → **Yazı tipi stili** → daha fazla font indir.
  Katalogda Old Turkic olmayabilir; yoksa §5.2'ye geçin.
- Diğer markalarda sistem geneli font değiştirme seçeneği genellikle yoktur.

### 5.2 Font dosyasını edinin

**Noto Sans Old Turkic** (SIL Open Font License) yetkin fonttur ve işimize yeter:

- Resmî kaynak: https://notofonts.github.io/old-turkic — GitHub sürümü
  `notofonts/old-turkic`, son sürüm `NotoSansOldTurkic-v2.004`
  (zip: `https://github.com/notofonts/old-turkic/releases/download/NotoSansOldTurkic-v2.004/NotoSansOldTurkic-v2.004.zip`).
- Google Fonts'ta da var ("Noto Sans Old Turkic"). Kapsadığı aralıklar
  (Google Fonts API'sinden doğrulandı): **U+205A, U+2E30, U+10C00–10C48** —
  yani bizim 40 harf + iki noktalama — **artı latin ve latin-ext** (Türkçe harfler
  dâhil). Bu ikinci kısım §5.3 için önemli.

Telefona indirme tek başına yetmez; Android o dosyayı sistem düşüş zincirine
otomatik eklemez. Sistem geneli font kurmanın yaygın yolları:

- **Root/Magisk modülü** ile `/system/fonts` içine TTF + font yapılandırması
  (en kalıcı yol; root gerektirir).
- **Üçüncü parti font uygulamaları** (markaya göre çalışır; bir kısmı root,
  bir kısmı Good Lock gibi üretici arayüzü ister). Sonuç üreticiye bağlıdır.
- Hiçbiri olmuyorsa §5.3'ü değerlendirin ya da cihazı bekletin — bu layout'u
  "tofu ile" teslim etmeyiz.

### 5.3 Son çare: klavyenin kendi fontunu değiştirmek (gelişmiş)

FUTO, tuş etiketlerini tema fontuyla çizer: tema font tanımlamışsa o kullanılır,
yoksa sistem varsayılanı (kaynak: `Key.kt:395-403`,
`DynamicThemeProvider.kt:64-67`, `AdvancedThemeOptions.kt:35`,
tema fontu `decodeUtils.kt:102-115` üzerinden yükleniyor). Yani **font gömülü bir
FUTO teması** ithal etmek tuşları Göktürkçe gösterebilir.

Uyarılar: bu ayar **klavyenin tamamını** etkiler — Latin etiketler, öneri
çubuğu vs. de o fontla çizilir. Noto Sans Old Turkic latin + latin-ext kapsadığı
için (§5.2) Türkçe etiketler korunabilir, fakat bu yol **bizim tarafımızdan henüz
test edilmedi**; deneyecekseniz sonucu bize yazın.

## 6. Sorun giderme

| Belirti | Olası neden | Ne yapmalı |
| --- | --- | --- |
| Tuşlarda kutu/boşluk | Cihazda Orkhon fontu yok | §5 |
| Listede "Göktürkçe" yok, `otk` var | `names.yaml` kaydı eksik | upstream ek için `docs/mapping-ekleri.md` |
| Dil listesinde hiç yok | Layout sürümle gelmemiş (merge+sürüm şartı) veya mapping kaydı yok | Yol B'ye geçin; bkz. §0 ve `docs/mapping-ekleri.md` |
| Custom Layout kaydedince "error" klavye | YAML parse hatası (motor bilinmeyen alanları reddeder) | YAML'ı olduğu gibi yeniden yapıştırın; hâlâ oluyorsa hata detayını BugViewer'dan alıp bize iletin |
| Uzun basmada rakam/aksan çıkıyor | `OnlyExplicit` bastırması çalışmıyor | bildirin; layout tarafında attribute eksik |
| Göktürk harfinden sonra backspace yarım siliyor | Motorun surrogate davranışı | bildirin — "dur, konuş" kapısı |

## 7. Bu rehberde doğrulanmayı bekleyenler

- Tuş adları/noktalama yerleşimi → **doğrulandı** (Task 3 nihai YAML'ı,
  doğrulayıcı 42/42).
- Tofu durumu, surrogate girişi, backspace birliği, RTL akış → **doğrulandı**
  (telefon spike'ı, Pixel 8a; kanıt: `spike/ekran-goruntuleri/`).
- §5.3'ün tema-font yolu kaynakta doğrulandı ama pratikte denenmedi.
