# Upstream'e gidecek `mapping.yaml` / `names.yaml` ekleri

Task 4 Step 3. Amaç: `futo-org/futo-keyboard-layouts` deposuna açılacak PR'ın
**hazır malzemesi**. Diff'ler 2026-11-27 tarihinde depo HEAD'i olan
`fb4dad27` üzerinden okunan gerçek bağlam satırlarıyla yazıldı.

> **Doğrulama notu (T5):** Layout YAML'ı (Task 3) nihai ve eklerle **birebir
> uyumlu**: dosya adı `old-turkic-orkhon`, `name: Göktürkçe / Orkhon`
> (R4 incelemesi + doğrulayıcı 42/42). Ekler artık değişmez; yalnız
> `names.yaml` içindeki `<PR-NO>` yer tutucusu PR açılınca dolar.

## 0. Üç parça birlikte gelir

| Parça | Yol | Durum |
| --- | --- | --- |
| Layout | `OldTurkic/old-turkic-orkhon.yaml` | yeni dosya — içeriği Task 3'ün çıktısı |
| Dil eşlemesi | `mapping.yaml` | mevcut dosyaya 2 satır ekleme |
| Görüntü adları | `names.yaml` | mevcut dosyaya 5 satır ekleme |

Sebep: `mapping.yaml`'daki bir ad karşılıksız kalırsa motor exception atıyor
(`LayoutManager.kt:79`), ve `names.yaml` olmadan dil listesinde "Göktürkçe"
yerine düz `otk` yazıyor (kaynak incelemesi).

## 1. `mapping.yaml`

Kural: değer, layout dosyasının **uzantısız yaprak adıdır**
(`LayoutManager.kt:186`); dizin adı eşleşmede etkili değildir. Anahtar birebir
`otk` olmalı — scriptsiz yazılmalı, çünkü `SelectLayoutsScreen`
`key.language == locale.language && key.script == locale.script` filtresi
kullanıyor ve `Locale.forLanguageTag("otk")` scriptsiz `Locale` üretir
(`AddLanguage.kt:149-153`).

Depoda `o` harfiyle başlayan hiçbir dil anahtarı yok; alfabetik blok
`abq` (satır 2) → `zz` (satır 940) arasında gidiyor, `nio` (676) ile `pa_IN`
(678) arasına `otk` girer:

```diff
   nio:
     - nganasan
+  otk:
+    - old-turkic-orkhon
   pa_IN:
     - gurmukhi
```

Not: dosyanın sonunda alfabetik olmayan kuyruk var (`ja`, `ipa` sonradan
eklenmiş). Biz kurallı davranıp alfabetik yerine ekliyoruz.

## 2. `names.yaml`

Dosyanın kendi kuralı: tanınmayan diller için en az **İngilizce ad** ve
**kendi adı**; gerekirse ek bir ad daha (`names.yaml:1-3`). Motorun ad
çözümleme sırası: `inLocale` → `inLocale` dili → `entry[locale]` (kendi adı) →
`locale.language` → ilk giriş (`LayoutManager.kt:106-138`).

Bu sıraya göre üç anahtar veriyoruz: `en` (İngilizce arayüz), `tr` (Türkçe
arayüz — hedef kitle), `otk` (kendi adı). Türkçe arayüzde `entry[tr]` ilk
denemede bulunur; İngilizce arayüzde `entry[en]` bulunur.

Dosya sonuna, depodaki gruplama alışkanlığına uygun biçimde (bkz. `# Uralic
languages (…PR…)` başlıkları) yorum başlığıyla eklenir:

```diff
 tkr_RU:
   en: Tsakhur
   tkr_RU: цӀаӀхна миз
+
+# Old Turkic (Göktürk / Orkhon) — https://github.com/futo-org/futo-keyboard-layouts/pull/<PR-NO>
+otk:
+  en: Old Turkic
+  tr: Göktürkçe
+  otk: Göktürkçe
```

`<PR-NO>` açıldıktan sonra doldurulur (depo, grup başlıklarında PR linki
verme alışkanlığında).

Ad seçimi gerekçesi: Unicode bloğunun resmî adı **Old Turkic**; Türkçe
kullanıcıların kullandığı ad **Göktürkçe** (Orkhon varyantı için "Göktürk
(Orkhon)"). `otk` ISO 639-3 kodu Eski Türkçe'nin tamamını kapsıyor, layout ise
Orkhon kümesini veriyor — bu fark issue'da açıkça söylenmeli (bkz. §5).

## 3. Layout dosyasının depo kurallarına uygunluğu

Kontrol listesi (layouts deposu `README.md` + `LayoutSpec.md`):

- [ ] Namespaced dizin + **benzersiz yaprak ad**: `OldTurkic/old-turkic-orkhon.yaml`
      (dizinler namespaced değil, bu yüzden ad `qwerty.yaml` gibi jenerik olamaz).
- [ ] `name:` alanı ilgili dilde yazılır (LayoutSpec → `name`) → `Göktürkçe / Orkhon`.
- [ ] `languages: [otk]` yazılıyor, ama **görünürlüğü sağlayan şey bu değil** —
      asıl mekanizma `mapping.yaml` (kaynak incelemesi).
- [ ] Her Göktürk karakteri kaçış + üstünde `# U+xxxxx AD` yorumu
      (LayoutSpec'in RTL tavsiyesi `LayoutSpec.md:106-121`; yardımcı düzlem için
      depo emsali yok — bkz. §4'ün son maddesi).
- [ ] Depo test matrisi telefona uygulandı (§5'teki gövdeye işlenir).

## 4. Issue'da önden sorulacaklar

1. **Kabul:** depoda "Contribution Standards" hâlâ yayınlanmamış bir standart
   vaat ediyor (*"Obscure layouts can serve to confuse users and bloat the
   layout list…"*). Göktürkçe belirgin biçimde niche — layout'un istenip
   istenmediği önce sorulmalı.
2. **`otk` görünürlüğü:** kaynak incelemesi `mapping.yaml` anahtarının yeterli
   olduğunu gösteriyor (kaynak incelemesi) — doğrulama amaçlı
   teyit istenebilir.
3. **Kaçış stratejisi:** depoda astral karakterler ham glifle yazılıyor (173
   YAML içinde 8 dosya ham astral, 0 dosya surrogate kaçışı). Bizim dosya
   **yalnız kaçış** kullanıyor; cihaz spike'ı surrogate'ı reddederse sekiz
   haneli `\U00010CXX` denenir, en son ham glife geçilir. Bu tercih PR'da
   gerekçesiyle söylenmeli.
4. **Sözlük yok:** öneri/otomatik düzeltme yok — `otk` sözlük indirme listesinde
   değil ve bu dil listesini etkilemiyor (kaynak incelemesi).

## 5. Issue / PR gövdesi — hazır taslak

Aşağısı upstream'e gidecek metin olduğu için İngilizce (dokümanın kendisi
Türkçe kalır). `<…>` yer tutucuları Task 3/5'te doldurulur.

```text
Title: Add Old Turkic (Orkhon) layout — otk

Hello!

This adds a keyboard layout for the Old Turkic (Orkhon) script, ISO 639-3
code `otk`. The layout covers the 40 Orkhon letters encoded in Unicode
(U+10C00–U+10C48) plus the two punctuation marks Unicode recommends for this
script: U+205A TWO DOT PUNCTUATION (word separator, matching the two-dot
tradition in the inscriptions) and U+2E30 RING POINT. Yenisei variants are
intentionally out of scope.

The arrangement follows the Turkish F-keyboard: each Orkhon sound sits on the
F key of the (historical) Turkish sound it corresponds to, so Turkish users
can reuse their finger memory. Thick/thin consonant pairs share one key
(primary = thick, long-press = thin); there is no shift key (`autoShift: false`)
since the script has no letter case. `moreKeyMode: OnlyExplicit` suppresses
automatic number/accent moreKeys. The script is RTL; letters are bidi class R,
so text reorders correctly in text fields.

Notes for review:

* Characters are written as Unicode escapes with a `# U+xxxxx NAME` comment
  above each one, following the RTL guidance in LayoutSpec.md. This is the
  first layout in this repo using escapes for supplementary-plane characters
  (existing ones use raw glyphs) — on-device testing so far shows <RESULT>.
* `otk` has no dictionary in the dictionary download list; that only means no
  suggestions/autocorrection, which is out of scope here.
* Device testing status (see the repo's contribution checklist):
  - split keyboard in landscape: <PASS/FAIL>
  - number row enabled / disabled: <…>
  - arrow keys enabled / disabled: <…>
  - long-press key settings in various orders: <…>
  - action key and contextual key (bottom row is customized: space carries
    U+205A as a long-press, since the `$space` template takes no moreKeys): <…>
  - full-character backspace on supplementary-plane characters: <…>
  - font presence (Noto Sans Old Turkic) on <N> devices/Android versions: <…>

Files:
* `OldTurkic/old-turkic-orkhon.yaml` (new)
* `mapping.yaml`: `otk` → `old-turkic-orkhon`
* `names.yaml`: display names (en / tr / own)

Happy to adjust anything to fit your inclusion standards.
```

## 6. Task 5'a not

- Issue önce, PR sonra (kullanıcının açık onayı şart — plan Global Constraint).
- PR merge olsa bile kullanıcının görmesi için motor tarafında submodule
  göstergesinin çekilmesi ve yeni sürüm çıkması gerekir
  (kaynak incelemesi) → `dist/` + Custom Layouts kanalı açık kalır.
- `docs/kullanim-rehberi.md` dağıtılacak talimatın çekirdeği; `dist/` içine
  oradan türetilir.
