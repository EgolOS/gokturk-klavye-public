#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Göktürk (Orkhon) FUTO layout doğrulayıcısı — CI'sız kalite kapısı (GK-T3).

Kullanım:
    python3 tools/validate_layout.py layout/OldTurkic/old-turkic-orkhon.yaml

PyYAML gerekir; sistem python'unda yoksa şu şekilde çalıştır:
    uv run --with pyyaml python3 tools/validate_layout.py <dosya>

Kontroller (brief + plan/Spec kısıtları):
  1. Beklenen 42 kod noktası (spec tablosu: 40 Orkhon harfi + U+205A + U+2E30)
     satırların primary + moreKeys değerlerinde eksiksiz ve fazlasız olmalı.
     (Not: ⁚/⸰ Spec gereği alt satırda — nokta/virgül tuşu ve space moreKey —
     bu yüzden küme TÜM satırlardan toplanır; brief'in "harf satırları"
     ifadesi noktalama konumu netleşmeden yazılmıştı, Spec esastır.)
  2. Tam 3 harf satırı (`letters`) bulunmalı.
  3. `moreKeyMode: OnlyExplicit` klavye düzeyi attributes'ta bulunmalı.
  4. `$shift` hiçbir yerde bulunmamalı (Orkhon'da harf durumu yok).
  5. `autoShift` ÜST DÜZEY anahtar olarak `false` olmalı; `attributes` içine
     yazılamaz (motor kaynağı: Keyboard.kt:293 üst düzey alan; KeyAttributes'ta
     yok — BaseKey.kt:150 — ve kaml katı parse ediyor, LayoutManager.kt:173).
  6. `languages` listesi `otk` içermeli (string veya liste biçimi kabul; motor
     SpacedListSerializer her ikisini de kabul ediyor, Util.kt:71).
  7. `$delete` bulunmalı (3. harf satırı sonunda; açık bottom satırı olduğu
     için motor otomatik eklemiyor).
  8. Ham glif yasağı: Göktürk harfleri ve ⁚/⸰ dosyada HAM olarak bulunamaz;
     yalnız kaçış (`\ud803\udcXX` surrogate çifti veya `\U00010CXX`) + üstlerinde
     `U+XXXX` kod noktalı yorum satırıyla yazılabilir (RTL dosya okunabilirliği).
  9. Tekrar eden karakter (GK-F M1): her beklenen karakter tam beklenen sayıda
     bulunmalı. Yalnız U+205A iki kez geçerli — Spec'in zorunlu kıldığı iki
     konum (nokta tuşu + space uzun basması); başka hiçbir karakter ikinci
     kez geçemez, tek eksik geçemez.
 10. Kalın/ince çift yönü (GK-F M2): her KALIN_INCE çiftinde birincil tuş =
     kalın, moreKeys = ince (Spec: "birincil kalın, uzun basma ince"); ters
     yazılmış çift artık sessiz geçmez.

Kapsam (GK-F M3 notu): bu kapı yalnız TAM layout içindir
(layout/OldTurkic/old-turkic-orkhon.yaml). spike/gokturk-spike.yaml ve
gokturk-spike-planB.yaml doğrulayıcıya beklenen olarak FAIL verir: kısmi
karakter kümesi + yorum satırlarındaki ham `⁚` (madde 8 taraması yorumları
da tarar). Bu bilinçli bir tasarım, kusur değil — spike koşumunu bloke
etmez.

Kaçış çifti birleştirme (R1 F3 kalıbı): PyYAML tek başına surrogate-pair
kaçışlarını parse edemez ("found invalid Unicode character escape code");
parse etmeden önce `\udXXX\udXXX` çiftleri `\U001XXXXX` biçimine çevrilir.
Bu kalıp yalnız doğrulayıcının aracıdır — layout dosyasının kendisi ham
surrogate kaçışında kalır. Kalıp cihazda doğrulandı (T2 spike, Pixel 8a,
2026-11-28): kaçışlar motorun kaml/snakeyaml-engine katmanında tek astral
kod noktasına çözülüyor (docs/spike-sonuclari.md madde 2).

Çıkış kodu: 0 = PASS, 1 = FAIL, 2 = çalıştırma hatası (dosya yok / PyYAML yok).
"""

import re
import sys
import unicodedata
from collections import Counter

try:
    import yaml
except ImportError:
    print("HATA: PyYAML bulunamadı. Şu şekilde çalıştırın:")
    print("  uv run --with pyyaml python3 tools/validate_layout.py <dosya>")
    print("  (veya pip install pyyaml)")
    sys.exit(2)

# --- Beklenen 42 kod noktası (spec "Karakter seti" bölümü; unicode.org
# nameslist ile Task 1'de doğrulandı) ---
VOKALLER = [0x10C00, 0x10C03, 0x10C06, 0x10C07]
TEK_UNSUZLER = [0x10C32, 0x10C22, 0x10C2F, 0x10C14, 0x10C41]
KALIN_INCE = [  # (kalın, ince) — birincil kalın, uzun basma ince
    (0x10C09, 0x10C0B),  # B
    (0x10C11, 0x10C13),  # D
    (0x10C0D, 0x10C0F),  # G
    (0x10C34, 0x10C1A),  # K
    (0x10C1E, 0x10C20),  # L
    (0x10C23, 0x10C24),  # N
    (0x10C3A, 0x10C3C),  # R
    (0x10C3D, 0x10C3E),  # S
    (0x10C43, 0x10C45),  # T
    (0x10C16, 0x10C18),  # Y
]
CIFT_SESLILER = [0x10C31, 0x10C36, 0x10C38, 0x10C1C, 0x10C2D, 0x10C28,
                 0x10C2A, 0x10C26, 0x10C21, 0x10C48, 0x10C30]
NOKTALAMA = [0x205A, 0x2E30]

BEKLENEN = set(VOKALLER) | set(TEK_UNSUZLER) | {c for cift in KALIN_INCE for c in cift} \
    | set(CIFT_SESLILER) | set(NOKTALAMA)
assert len(BEKLENEN) == 42, "Beklenen küme 42 kod noktası olmalı"

# Ham glif yasağı kapsamı: Orkhon bloğu + iki BMP noktalama işareti
HAM_GLIF_ARALIGI = [(0x10C00, 0x10C4F), (0x205A, 0x205A), (0x2E30, 0x2E30)]

# Surrogate çifti kaçışı: \udXXX (yüksek D800-DBFF) + \udXXX (alçak DC00-DFFF)
SURROGAT_CIFTI = re.compile(
    r'\\u([dD][89aAbB][0-9a-fA-F]{2})\\u([dD][c-fC-F][0-9a-fA-F]{2})')
# Sekiz haneli kaçış (Plan-B biçimi, R1 Ruling F2): \U0010C00
KACIS_U8 = re.compile(r'\\U([0-9a-fA-F]{8})')
# Dört haneli BMP kaçışı (\u205a); surrogate yarımı olmamalı
KACIS_U4 = re.compile(r'\\u([0-9a-fA-F]{4})')


def ad(cp):
    """Kod noktasının Unicode adı (yorumlarda/raporda kullanılan)."""
    try:
        return unicodedata.name(chr(cp))
    except ValueError:
        return "?adsiz?"


def ham_glif_kontrol(satirlar):
    """Dosyada ham Göktürk/⁚/⸰ glifi aranıyor mu."""
    hatalar = []
    for i, satir in enumerate(satirlar, 1):
        for j, ch in enumerate(satir):
            cp = ord(ch)
            if any(a <= cp <= b for a, b in HAM_GLIF_ARALIGI):
                hatalar.append(
                    f"satır {i}, sütun {j+1}: HAM GLIF yasak: U+{cp:04X} ({ad(cp)}) "
                    f"— kaçış + Unicode yorum satırı kullan")
    return hatalar


def surrogat_birlestir(metinden):
    r"""Parse öncesi surrogate-çifti kaçışlarını tek \U kaçışına çevir (F3 kalıbı)."""
    def repl(m):
        yuksek = int(m.group(1), 16)
        alcak = int(m.group(2), 16)
        cp = 0x10000 + ((yuksek - 0xD800) << 10) + (alcak - 0xDC00)
        return f"\\U{cp:08X}"
    return SURROGAT_CIFTI.sub(repl, metinden)


def kacis_yorum_kontrol(satirlar):
    """Her beklenen-karakter kaçışının aynı satırda veya üstündeki bitişik
    yorum bloğunda U+XXXX etiketi bulunmalı (ham glif yasağının karşılığı)."""
    hatalar = []
    for i, satir in enumerate(satirlar):
        # Bu satırdaki beklenen kod noktalarını topla (üç kaçış biçimi)
        cps = set()
        eslesmis_araliklar = []
        for m in SURROGAT_CIFTI.finditer(satir):
            yuksek = int(m.group(1), 16)
            alcak = int(m.group(2), 16)
            cps.add(0x10000 + ((yuksek - 0xD800) << 10) + (alcak - 0xDC00))
            eslesmis_araliklar.append(m.span())
        for m in KACIS_U8.finditer(satir):
            cps.add(int(m.group(1), 16))
        for m in KACIS_U4.finditer(satir):
            if any(a <= m.start() < b for a, b in eslesmis_araliklar):
                continue  # surrogate çiftinin parçası
            cps.add(int(m.group(1), 16))
        beklenen_kacislar = {cp for cp in cps if cp in BEKLENEN}
        if not beklenen_kacislar:
            continue
        # Yorum bloğu: aynı satırdaki satır-sonu yorum + üstteki bitişik
        # tam-yorum satırları
        blok = []
        k = satir.find('#')
        if k >= 0:
            blok.append(satir[k:])
        j = i - 1
        while j >= 0:
            s = satirlar[j].strip()
            if s.startswith('#'):
                blok.append(s)
                j -= 1
            else:
                break
        blok_metni = ' '.join(blok).upper()
        for cp in sorted(beklenen_kacislar):
            if f"U+{cp:04X}" not in blok_metni:
                hatalar.append(
                    f"satır {i+1}: U+{cp:04X} ({ad(cp)}) kaçışının üstünde/aynı "
                    f"satırda 'U+{cp:04X}' etiketli Unicode yorum satırı yok")
    return hatalar


def spec_karakterleri(spec, toplanan, rol=None):
    """Bir keyspec/etiket dizesinden yazdırılan karakter kod noktalarını topla.

    `toplanan` sözlük: {'tum': [...], 'primary': [...], 'moreKeys': [...]} —
    liste sayım, tekrar eden karakter denetimini (madde 9); `rol` kaydı
    kalın/ince çift yönü denetimini (madde 10) mümkün kılar.
    """
    if not isinstance(spec, str):
        return
    s = spec.strip()
    if not s or s.startswith('$') or s.startswith('!'):
        return  # şablon tuş ($delete vb.) ya da ikon/kod spec'i (!icon/...)
    if '|' in s:
        s = s.split('|')[-1]  # keyspec: etiket|çikti — yazdırılan çıktıdır
        if s.startswith('!'):
            return
    for ch in s:
        cp = ord(ch)
        toplanan['tum'].append(cp)
        if rol:
            toplanan[rol].append(cp)


def tus_karakterleri(tus, toplanan):
    """Bir tuş tanımından (string / liste / base-tanım sözlüğü) karakter topla.

    Rol ayrımı: liste tuşta ilk girdi primary, kalanlar moreKeys; base
    tanımında `spec` primary, `moreKeys` girdileri moreKeys.
    """
    if isinstance(tus, str):
        spec_karakterleri(tus, toplanan, 'primary')
    elif isinstance(tus, list):
        if tus:
            spec_karakterleri(tus[0], toplanan, 'primary')
            for mk in tus[1:]:
                spec_karakterleri(mk, toplanan, 'moreKeys')
    elif isinstance(tus, dict):
        if 'spec' in tus:
            spec_karakterleri(tus['spec'], toplanan, 'primary')
        mk = tus.get('moreKeys')
        if isinstance(mk, str):
            for parc in mk.split(','):
                spec_karakterleri(parc.strip(), toplanan, 'moreKeys')
        elif isinstance(mk, list):
            for m in mk:
                spec_karakterleri(m, toplanan, 'moreKeys')
        # case-tuş alternatifleri (bizde yok ama genel doğrulayıcı olsun)
        for alt in ('normal', 'shifted', 'shiftedManually', 'shiftLocked',
                    'symbols', 'symbolsShifted'):
            if alt in tus and isinstance(tus[alt], (str, list, dict)):
                tus_karakterleri(tus[alt], toplanan)


def satir_girdileri(deger):
    """letters/bottom satır değerini girdi listesine çevir (string kısayolu dahil)."""
    if isinstance(deger, str):
        return deger.split(' ')
    if isinstance(deger, list):
        return deger
    return []


def main():
    if len(sys.argv) != 2:
        print("Kullanım: python3 tools/validate_layout.py <layout.yaml>")
        return 2
    yol = sys.argv[1]
    try:
        with open(yol, encoding='utf-8') as f:
            ham = f.read()
    except OSError as e:
        print(f"HATA: dosya okunamadı: {e}")
        return 2

    satirlar = ham.splitlines()
    hatalar = []

    # Yorumlardan arınmış "kod metni": $shift/$delete kontrolleri yorum
    # metninden etkilenmemeli (dosyadaki yorumlar bu adları anabiliyor).
    # Not: kaçışlı dizilerimizde '#' karakteri yok; basit kesim yeterli.
    kod_metni = '\n'.join(
        satir[:satir.find('#')] if '#' in satir else satir
        for satir in satirlar)

    # 8a. Ham glif yasağı (raw metinde)
    hatalar += ham_glif_kontrol(satirlar)

    # 4. $shift yokluğu (yorum hariç kod metninde)
    if '$shift' in kod_metni:
        hatalar.append("'`$shift`' bulunamaz: Orkhon alfabesinde harf durumu yok")

    # 7. $delete varlığı (yorum hariç kod metninde)
    if '$delete' not in kod_metni:
        hatalar.append("'`$delete`' bulunamadı: 3. harf satırı sonunda olmalı "
                       "(açık bottom satırında motor otomatik eklemez)")

    # 8b. Kaçış + yorum satırı kuralı (raw metinde, birleştirmeden ÖNCE)
    hatalar += kacis_yorum_kontrol(satirlar)

    # Parse (surrogate çiftleri birleştirildikten sonra)
    try:
        kb = yaml.safe_load(surrogat_birlestir(ham))
    except yaml.YAMLError as e:
        print("HATA: YAML parse edilemedi (surrogate çiftleri birleştirildikten "
              "sonra):")
        print(e)
        return 1
    if not isinstance(kb, dict):
        print("HATA: YAML üst düzey sözlük değil (Keyboard tanımı beklenir)")
        return 1

    # 2. Üç harf satırı
    satirlar_kb = kb.get('rows') or []
    harf_satirlari = [r for r in satirlar_kb if isinstance(r, dict) and 'letters' in r]
    if len(harf_satirlari) != 3:
        hatalar.append(f"3 harf satırı bekleniyor, {len(harf_satirlari)} bulundu")

    # 3. moreKeyMode: OnlyExplicit (klavye düzeyi attributes)
    attrs = kb.get('attributes') or {}
    if not isinstance(attrs, dict) or attrs.get('moreKeyMode') != 'OnlyExplicit':
        hatalar.append("klavye düzeyi attributes'ta 'moreKeyMode: OnlyExplicit' "
                       "bulunmalı (otomatik rakam/aksan moreKeys'ini bastırır)")

    # 5. autoShift: üst düzeyde ve false; attributes içinde YASAK
    if isinstance(attrs, dict) and 'autoShift' in attrs:
        hatalar.append("autoShift attributes İÇİNE yazılamaz (KeyAttributes'ta "
                       "alan yok; kaml katı parse eder ve cihazda layout'u "
                       "çökertir) — üst düzeye taşıyın: 'autoShift: false'")
    if kb.get('autoShift') is not False:
        hatalar.append("üst düzey 'autoShift: false' bulunmalı (Orkhon'da harf "
                       "durumu yok; motor varsayılanı true)")

    # 6. languages: otk (string veya liste kabul)
    diller = kb.get('languages')
    if isinstance(diller, str):
        diller = diller.split()
    if not isinstance(diller, list) or 'otk' not in [str(d).strip() for d in diller]:
        hatalar.append("'languages' listesi 'otk' içermeli (ISO 639-3 Eski "
                       "Türkçe)")

    # 1. Karakter kümesi: tüm satırlardan primary + moreKeys topla
    toplanan = {'tum': [], 'primary': [], 'moreKeys': []}
    for satir in satirlar_kb:
        if not isinstance(satir, dict):
            continue
        for tur in ('letters', 'bottom', 'numbers'):
            if tur in satir:
                for girdi in satir_girdileri(satir[tur]):
                    tus_karakterleri(girdi, toplanan)
    kume = set(toplanan['tum'])
    eksik = sorted(BEKLENEN - kume)
    fazla = sorted(cp for cp in kume if cp not in BEKLENEN)
    for cp in eksik:
        hatalar.append(f"EKSİK karakter: U+{cp:04X} {ad(cp)}")
    for cp in fazla:
        hatalar.append(f"FAZLA karakter: U+{cp:04X} {ad(cp)} "
                       f"(beklenen 42 kümesinde yok)")

    # 9. Tekrar eden karakter denetimi (GK-F M1): her beklenen karakter tam
    # beklenen sayıda bulunmalı. Yalnız U+205A iki kez meşru (nokta tuşu +
    # space uzun basması — Spec'in zorunlu iki konumu); diğerleri tam bir kez.
    BEKLENEN_SAYI = {cp: (2 if cp == 0x205A else 1) for cp in BEKLENEN}
    sayim = Counter(toplanan['tum'])
    for cp in sorted(BEKLENEN):
        if sayim[cp] > BEKLENEN_SAYI[cp]:
            hatalar.append(f"TEKRAR eden karakter: U+{cp:04X} ({ad(cp)}) "
                           f"{sayim[cp]} kez bulunuyor "
                           f"(beklenen {BEKLENEN_SAYI[cp]} kez)")
        elif sayim[cp] < BEKLENEN_SAYI[cp]:
            hatalar.append(f"EKSİK tekrar: U+{cp:04X} ({ad(cp)}) yalnız "
                           f"{sayim[cp]} kez bulunuyor "
                           f"(beklenen {BEKLENEN_SAYI[cp]} kez)")

    # 10. Kalın/ince çift yönü denetimi (GK-F M2): Spec "birincil = kalın,
    # uzun basma = ince" diyor; ters yazılmış çift sessiz geçmesin.
    primary = set(toplanan['primary'])
    morekeys = set(toplanan['moreKeys'])
    for kalın, ince in KALIN_INCE:
        if kalın not in primary:
            hatalar.append(f"kalın/ince çifti ters: U+{kalın:04X} ({ad(kalın)}) "
                           f"birincil (primary) tuşta bulunamadı — birincil = "
                           f"kalın olmalı")
        if ince not in morekeys:
            hatalar.append(f"kalın/ince çifti ters: U+{ince:04X} ({ad(ince)}) "
                           f"moreKeys'te bulunamadı — uzun basma = ince olmalı")

    # Rapor
    print(f"DOĞRULAMA: {yol}")
    print(f"  harf satırı: {len(harf_satirlari)}/3 | "
          f"toplanan karakter: {len(kume & BEKLENEN)}/42 | "
          f"eksik: {len(eksik)} | fazla: {len(fazla)}")
    if hatalar:
        print(f"\nSONUÇ: FAIL — {len(hatalar)} hata")
        for h in hatalar:
            print(f"  - {h}")
        return 1
    print("\nSONUÇ: PASS — 42/42 karakter, yapı ve kaçış kuralları doğru")
    return 0


if __name__ == '__main__':
    sys.exit(main())
