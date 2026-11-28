# Göktürk (Orkhon) F klavye düzeni — FUTO Keyboard

Göktürk (Orkhon) alfabesini [FUTO Keyboard](https://keyboard.futo.org/) için
hazırlanmış bir YAML klavye yerleşimi olarak canlı tutan depo: 40 Orkhon harfi
(U+10C00–U+10C48) + kitabe noktalaması (`⁚` U+205A, `⸰` U+2E30) — **Türkçe
F klavye** mantığıyla (ses sıklığı + ünlü yerleşimi) dizilmiş 3 satır.

Shift yok (Orkhon alfabesinde harf durumu yok); kalın/ince sessiz ikilileri
tek tuşta: basınca kalın, uzun basınca ince. Kelime ayırıcı `⁚` nokta
tuşunda ve space uzun basmasında; başlık işareti `⸰` virgül tuşunda.

![Tam layout — Custom Layouts derleme önizlemesi](spike/ekran-goruntuleri/07-tam-layout-derleme-onizleme.png)

## Neden F klavye?

Yerleşim F klavyenin **mantığını** taşır, tuş konumlarını değil: Orkhon'un 40
harfi 29 tuşluk F kutusuna birebir sığmadığı için sesler F'teki gibi sıklığa
göre dizildi. Ünlüler F'teki ünlü evlerinin mantığında
(`e/ı/o/u`), en sık sesler ana satırda; `f` tuşu Göktürk `P`'ye tarihsel
karşılığıyla oturur.

## Kurulum (özet)

Layout, FUTO Keyboard'un **nightly** sürümündeki *Custom Layouts* özelliğiyle
eklenir (kararlı sürümde Custom Layouts yoktur):

1. [Nightly APK](https://dl.keyboard.futo.org/nightly.apk)'yı kurun.
2. FUTO ayarları → **Help & Feedback** → version koduna **8 kez dokunun** →
   **Developer Settings → Custom Layouts → Create new layout**.
3. `layout/OldTurkic/old-turkic-orkhon.yaml` dosyasının tam metnini editöre
   yapıştırın ve kaydedin.

Adım adım anlatım + font yönlendirmesi (tofu çıkarsa): `dist/KURULUM.md` ·
kullanım detayları: `docs/kullanim-rehberi.md`.

## Yerleşim — F tuşu eşlemesi

**Üst satır**

| F tuşu | Birincil | Uzun basma (ince çift) |
| --- | --- | --- |
| `ğ` | `𐰭` U+10C2D ENG | — |
| `h` | `𐱁` U+10C41 ESH | — |
| `i` | `𐰸` U+10C38 OQ | — |
| `ö` | `𐰜` U+10C1C OEK | — |
| `z` | `𐰶` U+10C36 IQ | — |
| `s` | `𐰲` U+10C32 EC | — |
| `x` | `𐰡` U+10C21 ELT | — |
| `ü` | `𐰰` U+10C30 OP | — |
| `—` | `𐰨` U+10C28 ENC | — |
| `—` | `𐰪` U+10C2A ENY | — |

**Ana satır**

| F tuşu | Birincil | Uzun basma (ince çift) |
| --- | --- | --- |
| `f` | `𐰯` U+10C2F EP | — |
| `d` | `𐰣` U+10C23 AN | `𐰤` U+10C24 |
| `k` | `𐰴` U+10C34 AQ | `𐰚` U+10C1A |
| `s` | `𐰽` U+10C3D AS | `𐰾` U+10C3E |
| `y` | `𐰱` U+10C31 IC | — |
| `ı` | `𐰃` U+10C03 I | — |
| `o` | `𐰆` U+10C06 O | — |
| `e` | `𐰀` U+10C00 A | — |
| `u` | `𐰇` U+10C07 OE | — |
| `b` | `𐰺` U+10C3A AR | `𐰼` U+10C3C |
| `t` | `𐱃` U+10C43 AT | `𐱅` U+10C45 |

**Alt satır**

| F tuşu | Birincil | Uzun basma (ince çift) |
| --- | --- | --- |
| `c` | `𐰉` U+10C09 AB | `𐰋` U+10C0B |
| `ç` | `𐰑` U+10C11 AD | `𐰓` U+10C13 |
| `p` | `𐰍` U+10C0D AG | `𐰏` U+10C0F |
| `ş` | `𐰞` U+10C1E AL | `𐰠` U+10C20 |
| `v` | `𐰢` U+10C22 EM | — |
| `g` | `𐰔` U+10C14 EZ | — |
| `ÿ` | `𐰖` U+10C16 AY | `𐰘` U+10C18 |
| `w` | `𐰦` U+10C26 ENT | — |
| `ß` | `𐱈` U+10C48 BASH | — |

**Alt satır (bottom):** `⸰` U+2E30 virgül tuşunda · `⁚` U+205A nokta
tuşunda ve space uzun basmasında.

Kanıt kareleri: `spike/ekran-goruntuleri/` (derleme önizlemesi, RTL karışık
metin, uzun-basma çiftleri, space uzun basması).

## Doğrulama

```
uv run --with pyyaml python3 tools/validate_layout.py layout/OldTurkic/old-turkic-orkhon.yaml
```

42/42 karakter kümesi + yapı kontrolleri (shift yok, `OnlyExplicit`, kaçış
kuralları, kalın/ince çift yönü). Cihazda doğrulandı: **Pixel 8a / Android 17
/ FUTO nightly** — tofu yok, surrogate girişi tam karakter, backspace tek
vuruşta tam siliyor, RTL akış doğru, uzun-basma çiftleri çalışıyor.

## Upstream

Bu layout `futo-org/futo-keyboard-layouts` deposuna önerildi:
[futo-org/futo-keyboard-layouts #333](https://github.com/futo-org/futo-keyboard-layouts/issues/333).
Merge edilip yeni bir sürümle geldiğinde resmî FUTO Keyboard'un dil
listesinde "Göktürkçe" olarak görünecek; o zamana kadar Custom Layouts
kanalı geçerlidir. Upstream'e gidecek `mapping.yaml` / `names.yaml` ekleri:
`docs/mapping-ekleri.md`.

## Katkı

Fork → değişiklik → `tools/validate_layout.py` ile doğrulama → PR.
YAML'da Göktürk karakterleri **yalnız Unicode kaçışı** (`\ud803\udcXX`) ve
üstlerinde `# U+XXXXX AD` yorumuyla yazılır (ham glif yok — dosya RTL
okunabilirliği). Davranış değişikliği olan PR'larda cihaz testi beklenir.

## Lisans

MIT — bkz. `LICENSE`. Upstream hedef deposu (`futo-org/futo-keyboard-layouts`)
Apache-2.0'dır; MIT lisansı bu amaçla uyumludur (atıf korunur).
